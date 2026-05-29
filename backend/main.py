from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os
from datetime import datetime

from config import UPLOAD_DIR, OUTPUT_DIR, RECIPIENT_EMAIL
from utils import validate_file, get_unique_filename
from processing import process_all_transformations
from email_service import send_results_email

# Initialize FastAPI
app = FastAPI(title="Logo Processing API", version="1.0")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/process")
async def process_logo(file: UploadFile = File(...)):
    """
    Main endpoint: Upload logo, process it, send email with results
    """
    temp_input_path = None
    
    try:
        # Step 1: Validate uploaded file
        validate_file(file)
        
        # Step 2: Save uploaded file temporarily
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        temp_filename = f"{timestamp}_{file.filename}"
        temp_input_path = os.path.join(UPLOAD_DIR, temp_filename)
        
        with open(temp_input_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Step 3: Create output directory for this session
        session_output_dir = os.path.join(OUTPUT_DIR, timestamp)
        os.makedirs(session_output_dir, exist_ok=True)
        
        # Step 4: Apply all three transformations
        output_paths = process_all_transformations(
            temp_input_path, 
            session_output_dir
        )
        
        # Step 5: Send email with attachments
        email_success, email_message = send_results_email(
            RECIPIENT_EMAIL,
            output_paths,
            file.filename
        )
        
        if not email_success:
            raise HTTPException(status_code=500, detail=email_message)
        
        # Step 6: Return success response
        return JSONResponse(
            status_code=200,
            content={
                "success": True,
                "silhouette": "generated",
                "border": "generated", 
                "grayscale": "generated",
                "email_status": "sent",
                "email_message": email_message,
                "original_filename": file.filename
            }
        )
        
    except HTTPException as he:
        raise he
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Processing failed: {str(e)}")
    
    finally:
        # Clean up temporary file
        if temp_input_path and os.path.exists(temp_input_path):
            try:
                os.remove(temp_input_path)
            except:
                pass

@app.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {"status": "healthy", "service": "Logo Processing API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
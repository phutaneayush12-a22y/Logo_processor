import os
from fastapi import HTTPException
from config import ALLOWED_EXTENSIONS, MAX_FILE_SIZE

def validate_file(file) -> None:
    """
    Validate uploaded file type and size
    """
    # Check file size
    file.file.seek(0, 2)  # Seek to end of file
    file_size = file.file.tell()
    file.file.seek(0)  # Reset to beginning
    
    if file_size > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail=f"File too large. Max size: {MAX_FILE_SIZE // (1024*1024)}MB"
        )
    
    # Check file extension
    file_extension = os.path.splitext(file.filename)[1].lower()
    if file_extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid file type. Allowed: {', '.join(ALLOWED_EXTENSIONS)}"
        )
    
    # That's it - no python-magic needed!
    return True

def get_unique_filename(original_filename: str, output_type: str) -> str:
    """
    Generate unique filename for outputs
    """
    import uuid
    timestamp = uuid.uuid4().hex[:8]
    return f"{output_type}_{timestamp}.png"
# Logo Processor - CV Transformations & Email Automation

## 📌 Overview
A backend service that accepts logo/image uploads, applies 3 computer vision transformations (Silhouette, Edge/Border, Grayscale), and automatically emails the results - all without manual steps after upload.

## 🛠 Tech Stack
- **Backend**: FastAPI (Python)
- **CV Processing**: OpenCV, Pillow, NumPy
- **Email**: SMTP (Gmail with App Password)
- **Frontend**: HTML/CSS/JavaScript (minimal)

## 📁 Project Structure

logo-processor/
├── backend/
│ ├── config.py # Environment configuration
│ ├── utils.py # Validation helpers
│ ├── processing.py # CV transformations
│ ├── email_service.py # Email sending logic
│ └── main.py # FastAPI application
├── frontend/
│ └── index.html # Upload UI
├── uploads/ # Temporary uploaded files
├── outputs/ # Generated images
├── .env # Environment variables
├── requirements.txt # Python dependencies
└── README.md # This file
text


## 🚀 Setup Instructions

### 1. Clone/Extract Project
```bash
cd logo-processor

2. Create Virtual Environment
bash

python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

3. Install Dependencies
bash

pip install -r requirements.txt

4. Configure Environment Variables

Create .env file in root directory:
env

SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your_email@gmail.com
SMTP_PASSWORD=your_app_password
RECIPIENT_EMAIL=receiver@example.com
UPLOAD_DIR=./uploads
OUTPUT_DIR=./outputs
MAX_FILE_SIZE=5242880

Getting Gmail App Password:

    Enable 2-Step Verification on your Google account

    Go to Security → App Passwords

    Generate for "Mail" → "Other" → Name it "LogoProcessor"

    Copy the 16-character password (remove spaces)

5. Run Backend Server
bash

cd backend
python main.py

Server runs at: http://localhost:8000
6. Open Frontend

Open frontend/index.html in browser OR serve with:
bash

# Using Python
python -m http.server 3000
# Then open http://localhost:3000

📡 API Endpoint
POST /process

Upload image and trigger transformations + email.

Request: Multipart form with file field
Response:
json

{
  "success": true,
  "silhouette": "generated",
  "border": "generated",
  "grayscale": "generated",
  "email_status": "sent",
  "original_filename": "logo.png"
}

🎯 Transformations Implemented
Output	Method	Description
Silhouette	Binary threshold + Morphological closing	Solid filled shape, no internal details
Edge/Border	Gaussian blur + Canny edge detection	Outline only, no filled areas
Grayscale	Color space conversion	Standard B&W version
📧 Email Automation

    Automatically triggered after successful processing

    All 3 output images attached

    Subject: "Processed Logo Output Results"

    HTML formatted email body

    No manual intervention required

🧪 Testing
bash

# Test with curl
curl -X POST http://localhost:8000/process \
  -F "file=@/path/to/logo.png"

⚠️ Error Handling

    Invalid file types (only PNG/JPG/JPEG allowed)

    File size >5MB rejected

    Processing failures return 500 with details

    Email failures return error status

🔧 Environment Variables
Variable	Required	Default	Description
SMTP_SERVER	Yes	smtp.gmail.com	Email server
SMTP_PORT	Yes	587	SMTP port
SMTP_USERNAME	Yes	-	Your email
SMTP_PASSWORD	Yes	-	App password
RECIPIENT_EMAIL	Yes	-	Where to send results
MAX_FILE_SIZE	No	5242880	5MB limit
📝 Notes

    Email recipient is configured via RECIPIENT_EMAIL env var (not hardcoded)

    All temporary files cleaned up after processing

    Outputs are saved with timestamps to avoid conflicts

    CORS enabled for local development
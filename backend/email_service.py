import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.image import MIMEImage
import os
from config import SMTP_SERVER, SMTP_PORT, SMTP_USERNAME, SMTP_PASSWORD, RECIPIENT_EMAIL

def send_results_email(recipient_email: str, output_paths: dict, original_filename: str):
    """
    Send email with all three generated images as attachments
    """
    try:
        print(f"📧 Preparing email for: {recipient_email}")
        
        # Create message
        msg = MIMEMultipart()
        msg['From'] = SMTP_USERNAME
        msg['To'] = recipient_email
        msg['Subject'] = "Processed Logo Output Results"
        
        # Email body
        body = f"""
        <h2>Logo Processing Complete</h2>
        <p>Original file: <strong>{original_filename}</strong></p>
        <p>The following transformations have been applied:</p>
        <ul>
            <li>✓ Silhouette (solid filled shape)</li>
            <li>✓ Edge/Border detection (outline only)</li>
            <li>✓ Grayscale conversion</li>
        </ul>
        <p>Please find attached the three generated images.</p>
        <br>
        <p>Best regards,<br>Logo Processing Service</p>
        """
        
        msg.attach(MIMEText(body, 'html'))
        
        # Attach images
        for output_type, file_path in output_paths.items():
            with open(file_path, 'rb') as f:
                img_data = f.read()
                img = MIMEImage(img_data, name=f"{output_type}.png")
                msg.attach(img)
            print(f"   ✅ Attached: {output_type}.png")
        
        # Send email
        print(f"📤 Sending email via {SMTP_SERVER}...")
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SMTP_USERNAME, SMTP_PASSWORD)
            server.send_message(msg)
        
        print(f"✅ Email sent successfully to {recipient_email}")
        return True, "Email sent successfully"
        
    except Exception as e:
        print(f"❌ Email failed: {str(e)}")
        return False, f"Email failed: {str(e)}"
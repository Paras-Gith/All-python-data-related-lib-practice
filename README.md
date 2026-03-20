# 📧 Flask Email Sender with Attachments

A simple Flask web application that allows users to send emails with attachments (e.g., resumes) using Gmail’s SMTP server.  
The app supports **To**, **CC**, and **BCC** recipients, and uses environment variables for secure credential management.

# Features
- Send emails via Gmail SMTP
- Attach files (e.g., resumes)
- Support for multiple recipients (To, CC, BCC)
- Secure credential handling with .env
- Simple web interface with Flask templates

# Requirements
- Python 3.8+
- Flask
- smtplib (built-in)
- python-dotenv

# Installation

1. Clone the repository:
   bash:
   git clone https://github.com/your-username/flask-email-sender.git
   cd flask-email-sender
  
2. Create a virtual environment and activate it:
   bash
   python -m venv venv
   source venv/bin/activate   # Linux/Mac
   venv\Scripts\activate      # Windows
   
3. Install dependencies:
   bash:
   pip install -r requirements.txt


# Environment Setup

Create a .env file in the project root:
env
SENDER_EMAIL=your_email@gmail.com
PASSWORD=your_app_password

⚠️ **Important:**  
- Use a Gmail **App Password** instead of your actual password.  
- Enable 2FA in Gmail and generate an app password from [Google Account Security](https://myaccount.google.com/security).


# Usage

1. Run the Flask app:
   bash
   python app.py
  
2. Open in browser
   
3. Fill in the form:
   - Receiver email(s) (comma-separated)
   - Subject
   - Body
   - CC / BCC (optional)
   - Upload resume (attachment)

4. Submit → Email will be sent via Gmail SMTP.

# Project Structure
flask-email-sender/
│── app.py              # Main Flask application
│── templates/
│   ├── index.html      # Email form
│   └── success.html    # Success page
│── .env                # Environment variables
│── requirements.txt    # Dependencies
│── README.md           # Documentation

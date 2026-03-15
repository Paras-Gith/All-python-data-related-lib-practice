from flask import Flask, render_template, request
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/send", methods=["POST"])
def send_email():
    receiver_email = request.form["receiver"]
    subject = request.form["subject"]
    body = request.form["body"]
    cc_raw = request.form.get("cc", "")
    bcc_raw = request.form.get("bcc", "")
    resume = request.files["resume"]

    sender_email = os.getenv("SENDER_EMAIL", "")
    password = os.getenv("PASSWORD", "")

    receiver_list = [x.strip() for x in receiver_email.split(",") if x.strip()]
    cc_list       = [x.strip() for x in cc_raw.split(",")       if x.strip()]
    bcc_list      = [x.strip() for x in bcc_raw.split(",")      if x.strip()]

    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = receiver_email
    message["Subject"] = subject
    message.attach(MIMEText(body, "plain"))

    # attach resume
    part = MIMEBase("application", "octet-stream")
    part.set_payload(resume.read())
    encoders.encode_base64(part)
    part.add_header(
        "Content-Disposition",
        f"attachment; filename={resume.filename}",
    )
    message.attach(part)

    all_recipients = receiver_list + cc_list + bcc_list

    # send email
    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender_email, password)
            server.sendmail(sender_email, receiver_email, message.as_string())
        return render_template("success.html", receiver=receiver_email)
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    app.run(debug=True)
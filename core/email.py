import smtplib
import os
from email.message import EmailMessage
from dotenv import load_dotenv


load_dotenv()

#backround task (queue)
def send_real_welcome_email(user_email: str, user_name: str):
    msg = EmailMessage()
    msg['Subject'] = f"Welcome to FastApi. {user_name}"
    msg['From'] = os.getenv("MAIL_USERNAME")
    msg['To'] = user_email
    msg.set_content(f"Hello {user_name}, \n\nThank you for registering to our FastApi enterprice App!\n\n Best Regards, \nOmar")

    #Gmail Smtp
    try: 
        with smtplib.SMTP("smtp.gmail.com",587) as server:
            server.starttls()
            server.login(os.getenv("MAIL_USERNAME"), os.getenv("MAIL_PASSWORD"))
            server.send_message(msg)
        print(f"Email sent successfully to {user_email}")
    except Exception as e:
        print(f"Failed to send email: {e}")
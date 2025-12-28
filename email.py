import streamlit as st
import smtplib
from email.message import EmailMessage
from datetime import datetime,timedelta

user=("Utkarsh","utkarshiitb62@gmail.com","1234")

if "reminder" not in st.session_state:
    st.session_state.reminder=True:
reminder=st.checkbox("Remind me!",key="reminder")
if reminder:
    def email(user):
        email_address=user[1]
        email_password=user[2]

        def send_email(task,deadline):
            msg=EmailMessage()
            msg["Subject"]="Task Reminder"
            msg["From"]="tasky@gmail.com"
            msg["To"]=email_address
            msg.set_content(
                f"Task {task} is due on {deadline} (2 days left)."
            )

            with smtplib.SMTP_SSL("smtp.gmail.com",465) as server:
                server.login(email_address,email_password)
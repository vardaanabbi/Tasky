import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from database import database_connection
from apscheduler.schedulers.blocking import BlockingScheduler
import os
from dotenv import load_dotenv
import streamlit as st 
import random

load_dotenv()
email_pass = os.getenv("server_email_pass")

server_email_add="Tasky3679@gmail.com"
server_email_pass= email_pass

def send_email(task,due_date,priority,email_to):
    msg=MIMEMultipart()
    msg["Subject"]="Task Reminder"
    msg["From"]=server_email_add
    msg["To"]=email_to
    msg.attach(MIMEText(f"Task {task} of priority:{priority} is due on {due_date}.","plain"))

    with smtplib.SMTP_SSL("smtp.gmail.com",465) as server:
        server.login(server_email_add,server_email_pass)
        server.send_message(msg)

def check_and_send_emails():
	conn = database_connection()
	cursor = conn.cursor()

	cursor.execute(f"SELECT email,task,deadline,priority FROM reminders where reminder='ON' AND task_status=0 AND reminded=0 AND custom_reminder<?",(datetime.now(),))
	tasks=cursor.fetchall()

	for email,task,deadline,priority in tasks:
			try:
				send_email(task,deadline,priority,email)

				cursor.execute(f"UPDATE reminders SET reminded=1 WHERE email=? AND task=? ", (email,task))
				conn.commit()

				print(f"Reminder Sent to user with email: {email} for task:{task}",)
			except Exception as e:
				print(f"***************[ERROR] Reminder:{e}**********************",)
	conn.close()

if __name__=="__main__":
	scheduler=BlockingScheduler()

	scheduler.add_job(
		check_and_send_emails,
		trigger="interval",
		seconds=1
	)
	scheduler.start()


st.session_state.otp = random.randint(1000,9999)
def send_email(email_to):
    msg=MIMEMultipart()
    msg["Subject"]="OTP for Email Verification"
    msg["From"]=server_email_add
    msg["To"]=email_to
    msg.attach(MIMEText(f"Welcome to Tasky . The OTP for your Tasky Web App is {st.session_state.otp} . Have a good day !" , "plain"))
    with smtplib.SMTP_SSL("smtp.gmail.com",465) as server:
        server.login(server_email_add,server_email_pass)
        server.send_message(msg)

try :
	send_email()
except Exception as e :
	print(" no such email found ! ")
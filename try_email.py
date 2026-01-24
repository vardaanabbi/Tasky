import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from apscheduler.schedulers.blocking import BlockingScheduler
import os
from dotenv import load_dotenv
import streamlit as st 
import random
import re 
from Email_reminder import send_email

load_dotenv()
email_pass = os.getenv("server_email_pass")

server_email_add="Tasky3679@gmail.com"
server_email_pass= email_pass

st.title("email verification")

st.session_state.otp = random.randint(1000,9999)

email = st.text_input("Enter your email id ")
email_form = r"^[a-zA-Z0-9._7%+-]+@[a-zA-Z0-9,-]+\.[a-zA-Z]{2,}$"
verify = re.fullmatch(email_form , email)
if email.split() :
    if verify :
        try :
            send_email(email)	
        except Exception as e :
            st.error(" no such email found ! ")
            print(" no such email found ! ") 
            st.error(e) 
    else :
        st.error("Please enter a valid email")  
else :
    pass 
      





st.session_state.otp = random.randint(1000,9999)
def send_email(email_to):
    msg=MIMEMultipart()
    msg["Subject"]="OTP for Email Verification"
    msg["From"]=server_email_add
    msg["To"]=email_to
    msg.attach(MIMEText(f"The OTP for your Tasky Web App is {st.session_state.otp}" , "plain"))
    with smtplib.SMTP_SSL("smtp.gmail.com",465) as server:
        server.login(server_email_add,server_email_pass)
        server.send_message(msg)

try :
	send_email()
except Exception as e :
	print(" no such email found ! ")
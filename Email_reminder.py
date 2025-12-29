import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import date, timedelta
from database import database_connection
from apscheduler.schedulers.blocking import BlockingScheduler

server_email_add="utkarshiitb62@gmail.com"
server_email_pass="dlloxkszlretierf"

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

	target=(date.today()+timedelta(days=2))
	today=date.today().isoformat()

	print(f"target:{target}, type: {type(target)}, today:{today}, type:{type(today)}")

	cursor.execute(f"SELECT email,task,deadline,priority FROM reminders where reminder='ON' AND task_status=0 AND reminded=0 AND deadline<=? AND deadline>?",(target,today))
	tasks=cursor.fetchall()

	for email,task,deadline,priority in tasks:
			user_table=email.replace("@", "_").replace(".", "_")
			try:
				send_email(task,deadline,priority,email)

				cursor.execute(f"UPDATE reminders SET reminded=1 WHERE email=? AND task=? ", (email,task))
				conn.commit()

				print(f"Reminder Sent for task:{task}",)
			except Exception as e:
				print(f"***************[ERROR] Reminder:{e}**********************",)
	conn.close()

if __name__=="__main__":
	scheduler=BlockingScheduler()

	scheduler.add_job(
		check_and_send_emails,
		trigger="interval",
		minutes=1
	)
	scheduler.start()
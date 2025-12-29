import smtplib
from email.message import EmailMessage
from datetime import date, timedelta
from database import database_connection

conn = database_connection()
cursor = conn.cursor()

cursor.execute("""SELECT email FROM Tasky_Users""")
emails=cursor.fetchall()

def send_email(task,due_date,email_address):
    msg=EmailMessage()
    msg["Subject"]="Task Reminder"
    msg["From"]="utkarshiitb62@gmail.com"
    msg["To"]=email_address
    msg.set_content(
        f"Task {task} is due on {due_date}."
    )

    with smtplib.SMTP_SSL("smtp.gmail.com",465) as server:
        server.login("utkarshiitb62@gmail.com","dlloxkszlretierf")
        server.send_message(msg)

def check_and_send_emails():
    for email in emails:
        email_address = email[0].replace("@", "_").replace(".", "_")

        target=(date.today()+timedelta(days=2))
        today=date.today().isoformat()
    
        cursor.execute(f"SELECT task,deadline FROM {email_address} where reminder='ON' AND task_status=0 AND reminded=0 AND deadline<=? AND deadline>?",(target,today))
        tasks=cursor.fetchall()

        for task,deadline in tasks:
            send_email(task,deadline,email)
            # cursor.execute(f"UPDATE {email_address} SET reminded=1 WHERE task={task} ")
            conn.commit()

    conn.close()
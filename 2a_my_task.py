import streamlit as st
from database import database_connection
from datetime import datetime
import time

PAGE_ID = "my_task"

if "last_page" not in st.session_state:
    st.session_state.last_page = None

if st.session_state.last_page != PAGE_ID:
    st.session_state.last_page = PAGE_ID

conn=database_connection()
cursor=conn.cursor()

st.markdown("""
    <style>
        /* Pills container */
        div[data-testid="stPills"] button {
            font-weight: 600;
            border-radius: 20px;
            padding: 6px 14px;
        }

        /* Ongoing */
        div[data-testid="stPills"] button:has(span:contains("Ongoing")) {
            background-color: #FEF3C7 !important;
            color: #92400E !important;
        }

        /* Upcoming */
        div[data-testid="stPills"] button:has(span:contains("Upcoming")) {
            background-color: #DBEAFE !important;
            color: #1E40AF !important;
        }

        /* Completed */
        div[data-testid="stPills"] button:has(span:contains("Completed")) {
            background-color: #DCFCE7 !important;
            color: #166534 !important;
        }
    </style>
""", unsafe_allow_html=True)

def task_category(deadline , task_status):
    if task_status == 1 :
        return "Completed"
    if task_status == -1:
        return "Pending"
    
    deadline_date = datetime.strptime(deadline , "%Y-%m-%d")
    now = datetime.now()

    time_left = deadline_date - now

    if time_left.total_seconds() <= 86400 :
        return"Ongoing"
    
    if time_left.total_seconds() > 86400 :
        return "Upcoming"
    
user_mail =st.session_state.user_mail
user_table = user_mail.replace("@", "_").replace(".", "_")

st.session_state.tasks_data={}

st.markdown("## 📋 My Tasks")
col1,col2=st.columns([0.7,0.3])
with col1:
    creteria=st.segmented_control("Task Status",options=["All","Ongoing" , "Upcoming" , "Completed","Pending"] , default= "Ongoing")

creteria2 = st.pills("Task Status" , options=["All","Ongoing" , "Upcoming" , "Completed","Pending"] , default= "Ongoing")

cursor.execute(
    f"SELECT id, task, deadline, priority, task_status, reminder FROM {user_table}"
)
rows = cursor.fetchall()

category_count={}


with col2:
    if creteria=='Completed':
        if st.button("Clear completed tasks"):
            cursor.execute(f"DELETE FROM {user_table} WHERE task_status=1")
            cursor.execute(f"DELETE FROM reminders WHERE task_status=1")
            conn.commit()
            st.toast("History cleared!! ✅")
            time.sleep(1)
            st.rerun()

if not rows:
    st.info("No tasks yet.")
else:
    for tid, task, deadline, priority, task_status, reminder in rows:
        category = task_category(deadline , task_status)
        category_count[category]=category_count.get(category,0)+1
        if creteria=="All":
            if category != creteria :
                pass
        else:
            if category != creteria :
                continue
        
        status = "✅ Done" if task_status else "⏳ Pending"
        st.markdown(
            f"""
        ### 📝 {task}
        **📅 Deadline:** {deadline} \n
        **🔥 Priority:** {priority} |
        **📧 Email Reminder:** {reminder}   |
        **📌 Status:** {status}
        """
        )

        if not task_status:
            if st.button("✔ Mark as Done", key=f"done_{tid}"):
                print(f"Task:{task} DONE✅")
                cursor.execute(
                    f"UPDATE {user_table} SET task_status=1 WHERE id=?", (tid,)
                )

                cursor.execute(
                    f"UPDATE reminders SET task_status=1 WHERE email=? AND task=?",
                    (user_mail, task),
                )
                conn.commit()
                st.rerun()
        st.divider()
    
    if category_count.get(creteria,0)==0 and creteria!="All" and creteria!="Upcoming":
        f"No {creteria.lower()} tasks."
    if creteria=="Upcoming":
        "Wohoo! No upcoming tasks 🥳"

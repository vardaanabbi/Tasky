import streamlit as st
from database import database_connection,sql


PAGE_ID = "my_task"
if "last_page" not in st.session_state:
    st.session_state.last_page = None
if st.session_state.last_page != PAGE_ID:
    st.session_state.last_page = PAGE_ID

conn=database_connection()
cursor=conn.cursor()

user_mail =st.session_state.user_mail
user_table = user_mail.replace("@", "_").replace(".", "_")

st.session_state.tasks_data={}

st.markdown("## 📋 My Tasks")

cursor.execute(
    f"SELECT id, task, deadline, priority, task_status, reminder FROM {user_table}"
)
rows = cursor.fetchall()

if not rows:
    st.info("No tasks yet.")
else:
    for tid, task, deadline, priority, task_status, reminder in rows:
        status = "✅ Done" if task_status else "⏳ Pending"
        st.markdown(
            f"""
        ### 📝 {task}
        **📅 Deadline:** {deadline}  
        **🔥 Priority:** {priority} 
        **📧 Email Reminder:** {reminder}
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

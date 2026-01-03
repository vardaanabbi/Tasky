import streamlit as st
from database import database_connection
from datetime import datetime, date,timedelta
import time

PAGE_ID = "my_task"

if "last_page" not in st.session_state:
    st.session_state.last_page = None

if st.session_state.last_page != PAGE_ID:
    st.session_state.last_page = PAGE_ID

conn = database_connection()
cursor = conn.cursor()

st.markdown(
    """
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
""",
    unsafe_allow_html=True,
)


def task_category(deadline, task_status):
    if task_status == 1:
        return "Completed"
    if task_status == -1:
        return "Pending"

    deadline_date = datetime.strptime(deadline, "%Y-%m-%d")
    now = datetime.now()

    time_left = deadline_date - now

    if time_left.total_seconds() <= 86400:
        return "Ongoing"

    if time_left.total_seconds() > 86400:
        return "Upcoming"


user_mail = st.session_state.user_mail
user_table = user_mail.replace("@", "_").replace(".", "_")

st.session_state.tasks_data = {}

st.markdown("## 📋 My Tasks")
col1, col2 = st.columns([0.7, 0.3])
with col1:
    criteria = st.segmented_control(
        "Task Status",
        options=["All", "Ongoing", "Upcoming", "Completed", "Pending"],
        default="Ongoing",
    )


cursor.execute(
    f"SELECT id, task, deadline, priority, task_status, reminder FROM {user_table}"
)
rows = cursor.fetchall()

order=[]
for row in rows:

        time_left = datetime.strptime(row[2], "%Y-%m-%d").date() - date.today()
        if time_left==timedelta(days=0):
            time_left=0.1
        rank=int(row[3])*0.6 + 0.4/float(str(time_left).split()[0])
        l=list(row)
        l.insert(0,rank)
        order.append(l)
order.sort(reverse=True)

with col2:
    if criteria == "Completed":
        if st.button("Clear completed tasks"):
            st.session_state["show_confirm_clear"]=True
            

if not rows:
    "No tasks yet."
else:
    category_count = {}
    for rank, tid, task, deadline, priority, task_status, reminder in order:
        category = task_category(deadline, task_status)
        category_count[category] = category_count.get(category, 0) + 1
        if criteria == "All":
            # print("here1")
            # if category != criteria:
            #     print("here2")
                pass
        else:
            if category != criteria:
                continue
        # print("here3")

        status = "✅ Done" if task_status else "⏳ Pending"
        st.markdown(
            f"""
        ### 📝 {task}
        **Task rating:** {rank} \n
        **📅 Deadline:** {deadline} |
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

    if (
        category_count.get(criteria, 0) == 0
        and criteria != "All"
        and criteria != "Upcoming"
        and criteria != None
    ):
        f"No {criteria.lower()} tasks."
    if category_count.get(criteria, 0) == 0 and criteria == "Upcoming":
        "Wohoo! No upcoming tasks 🥳"

if st.session_state.get("show_confirm_clear"):
    @st.dialog("Confirm deletion:")
    def confirm():
        st.info("Are you sure to clear the history of completed tasks?")
        st.caption("*This action cannot be undone.")

        cancel, yes = st.columns(2)
        with cancel:
            if st.button("❌Cancel"):
                st.session_state["show_confirm_clear"] = False
                st.rerun()
                

        with yes:
            if st.button("🗑️Yes, delete"):
                st.session_state["show_confirm_clear"] = False
                print(f"Task history cleared 🗑️")

                cursor.execute(f"DELETE FROM {user_table} WHERE task_status=1")
                cursor.execute(f"DELETE FROM reminders WHERE task_status=1")
                conn.commit()

                st.toast("History cleared!! ✅")
                time.sleep(1)
                st.rerun()

    confirm()
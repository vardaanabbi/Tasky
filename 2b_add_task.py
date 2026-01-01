import streamlit as st
from database import database_connection
from datetime import date

conn=database_connection()
cursor=conn.cursor()

PAGE_ID = "add_task"

if "last_page" not in st.session_state:
    st.session_state.last_page = None

if st.session_state.last_page != PAGE_ID:
    st.session_state.last_page = PAGE_ID

user_name =st.session_state.user_name
user_mail =st.session_state.user_mail
user_table = user_mail.replace("@", "_").replace(".", "_")

cursor.execute(f"SELECT task FROM {user_table}")
all_tasks = cursor.fetchall()

i = st.session_state.current_task
st.markdown(f"## ➕ Add Task {i}")

existing = st.session_state.tasks_data.get(i, {})

j= len(list(st.session_state.tasks_data.keys()))

task = st.text_input(
    "📝 Task Description", value=existing.get("task", ""), key=f"task_{i}"
).strip()

deadline = st.date_input(
    "📅 Deadline",
    value=existing.get("deadline", date.today()),
    min_value=date.today(),
    key=f"date_{i}",
)

priority = st.slider(
    "🔥 Priority", 1, 5, value=existing.get("priority", 1), key=f"diff_{i}"
)

reminder = st.checkbox(
    "📧Email Reminder", value=existing.get("reminder", False), key=f"remind_{i}"
)

def no_warning():
    if task == "":
            st.toast("Task cannot be empty",icon="❌")
    elif task in [
        t["task"] for idx, t in st.session_state.tasks_data.items() if idx != i
    ]:
        st.toast("Duplicate task not allowed", icon="❌")
    elif all_tasks and task in all_tasks[0]:
            st.toast("Task already exists in My Tasks", icon="❌")
    else:
        return True
    
# ✅ BUTTONS
col1, col2, col3, col4 = st.columns(4)

with col1:
    if i > 1:
        if st.button("⬅ Previous"):
            if task!="":
                st.session_state.tasks_data[i] = {
                    "task": task,
                    "deadline": deadline,
                    "priority": priority,
                    "reminder": reminder
                }
            st.session_state.current_task -= 1
            st.rerun()

with col2:
    if i < j and j > 1:
        if st.button("➡️ Next"):
            if no_warning():
                st.session_state.tasks_data[i] = {
                    "task": task,
                    "deadline": deadline,
                    "priority": priority,
                    "reminder": reminder
                }
                st.session_state.current_task += 1
                st.rerun()

with col3:
    if st.button("➕ Add"):
        if no_warning():
            st.session_state.tasks_data[i] = {
                "task": task,
                "deadline": deadline,
                "priority": priority,
                "reminder": reminder
            }
            st.session_state.current_task = j + 1
            st.rerun()

with col4:
    if st.button("✅ Submit"):
        if no_warning():
            st.session_state.tasks_data[i] = {
                "task": task,
                "deadline": deadline,
                "priority": priority,
                "reminder": reminder
            }

            for t in st.session_state.tasks_data.values():
                cursor.execute(
                    f"INSERT INTO {user_table} (task, deadline, priority, reminder) VALUES (?, ?, ?,?)",
                    (
                        t["task"],
                        str(t["deadline"]),
                        t["priority"],
                        "ON" if t["reminder"] else "OFF",
                    ),
                )
                cursor.execute(
                    f"INSERT INTO reminders (email, task, deadline, priority, reminder) VALUES (?,?,?,?,?)",
                    (
                        user_mail,
                        t["task"],
                        str(t["deadline"]),
                        t["priority"],
                        "ON" if t["reminder"] else "OFF",
                    ),
                )
                conn.commit()

            print("Added New Tasks➕")
            print(st.session_state.tasks_data)
            st.session_state.submitted = True
            st.session_state.tasks_data = {}
            st.session_state.current_task = 1
            st.rerun()

# SHOW SUCCESS MESSAGE
if st.session_state.submitted:
    st.toast("Task added successfully", icon="👍")
    st.session_state.submitted = False
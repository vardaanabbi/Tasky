import streamlit as st
from database import database_connection
from datetime import date, time, datetime, timedelta
import time as tx

conn = database_connection()
cursor = conn.cursor()

PAGE_ID = "add_task"

if "last_page" not in st.session_state:
    st.session_state.last_page = None

if st.session_state.last_page != PAGE_ID:
    st.session_state.current_task = 1
    st.session_state.last_page = PAGE_ID
    existing = {}
    st.session_state.tasks_data = {}

if st.session_state.submitted:
    st.toast("Task added successfully", icon=":material/check_circle:",duration=2)
    st.session_state.submitted=False

user_name = st.session_state.user_name
user_mail = st.session_state.user_mail
user_table = user_mail.replace("@", "_").replace(".", "_")

cursor.execute(f"SELECT task FROM {user_table}")
st.session_state.all_tasks = cursor.fetchall()

i = st.session_state.current_task
st.markdown(f"## :material/add_task: Add Task {i}")

existing = st.session_state.tasks_data.get(i, {})

j = len(list(st.session_state.tasks_data.keys()))

task = st.text_input(
    ":material/description: Task Description", value=existing.get("task", ""), key=f"task_{i}"
).strip()

deadline = st.date_input(
    ":material/calendar_today: Deadline",
    value=existing.get("deadline", date.today()),
    min_value=date.today(),
    key=f"date_{i}",
)

priority = st.slider(
    ":material/whatshot: Priority", 1, 5, value=existing.get("priority", 1), key=f"diff_{i}"
)

colm, coln = st.columns([1, 4])
with colm:
    reminder = st.checkbox(
        " :material/mark_email_unread: Email Reminder", value=existing.get("reminder", False), key=f"remind_{i}"
    )

if deadline >= date.today() + timedelta(days=2):
    def_reminder = datetime.combine(deadline - timedelta(days=1), time(9, 0, 0))
else:
    def_reminder = datetime.now()

with coln:
    if reminder:
        custom_remind =st.datetime_input(
                label=":material/circle_notifications: Set reminder",
                value=existing.get("custom_reminder", def_reminder),
                min_value=date.today(),
                max_value=datetime.combine(deadline, time(23, 59, 59)),
                key=f"custom_remind_{i}",
                width=150,
            )
        custom_reminder=custom_remind.strftime("%Y-%m-%d %H:%M:%S"+f".{custom_remind.microsecond}")
        
    else:
        custom_reminder = def_reminder


def no_warning():
    if task == "":
        st.toast("Task cannot be empty", icon=":material/dangerous:",duration=2)
    elif task in [
        t["task"] for idx, t in st.session_state.tasks_data.items() if idx != i
    ]:
        st.toast("Task already added !", icon=":material/dangerous:",duration=2)
    elif st.session_state.all_tasks and (task,) in st.session_state.all_tasks:
        st.toast("Task already exists in My Tasks", icon=":material/dangerous:",duration=2)
    else:
        return True


# ✅ BUTTONS
col1, col2, col3, col4 = st.columns(4)

with col1:
    if i > 1:
        if st.button(":material/arrow_left: Previous"):
            if task != "":
                st.session_state.tasks_data[i] = {
                    "task": task,
                    "deadline": deadline,
                    "priority": priority,
                    "reminder": reminder,
                    "custom_reminder": custom_reminder,
                }
            st.session_state.current_task -= 1
            st.rerun()

with col2:
    if i < j and j > 1:
        if st.button(":material/keyboard_arrow_right: Next"):
            if no_warning():
                st.session_state.tasks_data[i] = {
                    "task": task,
                    "deadline": deadline,
                    "priority": priority,
                    "reminder": reminder,
                    "custom_reminder": custom_reminder,
                }
                st.session_state.current_task += 1
                st.rerun()

with col3:
    if st.button(":material/add_circle: Add another Task"):
        if no_warning():
            st.session_state.tasks_data[i] = {
                "task": task,
                "deadline": deadline,
                "priority": priority,
                "reminder": reminder,
                "custom_reminder": custom_reminder,
            }
            st.session_state.current_task = j + 1
            st.rerun()
    

with col4:
    if st.button(":material/check_circle: Submit"):
        if no_warning():
            st.session_state.tasks_data[i] = {
                "task": task,
                "deadline": deadline,
                "priority": priority,
                "reminder": reminder,
                "custom_reminder": custom_reminder,
            }

            for t in st.session_state.tasks_data.values():
                cursor.execute(
                    f"INSERT INTO {user_table} (task, deadline, priority, reminder,custom_reminder) VALUES (?,?, ?, ?,?)",
                    (
                        t["task"],
                        str(t["deadline"]),
                        t["priority"],
                        "ON" if t["reminder"] else "OFF",
                        str(t["custom_reminder"]),
                    ),
                )
                cursor.execute(
                    f"INSERT INTO reminders (email, task, deadline, priority, reminder,custom_reminder) VALUES (?,?,?,?,?,?)",
                    (
                        user_mail,
                        t["task"],
                        str(t["deadline"]),
                        t["priority"],
                        "ON" if t["reminder"] else "OFF",
                        str(t["custom_reminder"]),
                    ),
                )
                conn.commit()

            print("Added New Tasks:material/add_circle:")
            print(st.session_state.tasks_data)
            st.session_state.submitted=True
            st.session_state.dark=st.session_state.dark
            st.session_state.last_page = "submitted"
            st.session_state.tasks_data = {}
            st.session_state.current_task = 1
            st.rerun()
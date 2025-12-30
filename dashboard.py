import streamlit as st
import time
from database import database_connection, sql
from datetime import datetime, date

def dashboard(user):

    # DATABASE
    conn = database_connection()
    cursor = conn.cursor()

    user_name = user[1]
    user_mail = user[2]
    user_pass = user[3]

    # CONVERT MAIL TO VALID TABLE NAME--------
    user_table = user_mail.replace("@", "_").replace(".", "_")

    # CREATE USER-SPECIFIC TASK TABLE
    cursor.execute(
        f"""
    CREATE TABLE IF NOT EXISTS {user_table} (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT UNIQUE,
        deadline TEXT,
        priority INTEGER,
        task_status INTEGER DEFAULT 0,
        reminder TEXT DEFAULT False
    )
    """
    )
    conn.commit()

    # SESSION STATE
    # defaults = {
    #     "animated": False,
    #     "page": "Home",
    #     "current_task": 1,
    #     "tasks_data": {},
    #     "error": "",
    #     "submitted": False
    # }

    # for k, v in defaults.items():
    #     if k not in st.session_state:
    #         st.session_state[k] = v

    if "animated" not in st.session_state:
        st.session_state.animated = False
    if "menu" not in st.session_state:
        st.session_state.menu = "Home"
    if "current_task" not in st.session_state:
        st.session_state.current_task = 1
    if "tasks_data" not in st.session_state:
        st.session_state.tasks_data = {}
    if "error" not in st.session_state:
        st.session_state.error = ""
    if "submitted" not in st.session_state:
        st.session_state.submitted = False
    if "dark_mode" not in st.session_state:
        st.session_state.dark_mode= False

    # LAYOUT
    
    if st.session_state.dark_mode:
        st.markdown(
        """
        <style>
        .stApp { background-color: black ; font-family: 'Inter', sans-serif; color: white; }
        .stSidebar {background: grey ;}

        h1 { font-size: 52px !important; font-weight: 900; color: #2563eb; }
        h2 { font-size: 32px; font-weight: 800; }
        h3 { font-size: 26px; font-weight: 700; }
        label { font-size: 22px; font-weight: 700; color: white;}
                    
        div.stButton > button {
            background-color: #2563eb;
            color: white;
            font-weight: 700;
            font-size: 18px;
            border-radius: 12px;
            padding: 12px 30px;
            transition: all 0.25s ease-in-out;
        }

        div.stButton > button:hover {
            background-color: #1e40af !important; /* dark blue */
            color: white !important;
            transform: translateY(-2px);
        }

        st
        </style>
        """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
        """
        <style>
        .stApp { background: white ; font-family: 'Inter', sans-serif; color: black; }
        h1 { font-size: 52px !important; font-weight: 900; color: #2563eb; }
        h2 { font-size: 32px; font-weight: 800; }
        h3 { font-size: 26px; font-weight: 700; }
        label { font-size: 22px; font-weight: 700; }
                    
        div.stButton > button {
            background-color: #2563eb;
            color: white;
            font-weight: 700;
            font-size: 18px;
            border-radius: 12px;
            padding: 12px 30px;
            transition: all 0.25s ease-in-out;
        }

        div.stButton > button:hover {
            background-color: #1e40af !important; /* dark blue */
            color: white !important;
            transform: translateY(-2px);
        </style>
        """,
            unsafe_allow_html=True,
        )
    

    def logout():
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun

    def go_to(page):
        st.session_state.menu = page

     
    # SIDEBAR

    st.sidebar.success("Select a page above :")
    st.sidebar.markdown("## 📊 Dashboard")
    pages = ["Home", "Add Tasks", "My Tasks", "Manage Tasks", "Settings"]
    menu = st.sidebar.radio("Choose your action:", pages, key="menu")
    st.sidebar.divider()
    st.sidebar.toggle("🌙 Dark mode", key="dark_mode")
    st.sidebar.divider()
    st.sidebar.button("🚪Logout", on_click=logout , key="logout_button")

    # Wish
    hour = datetime.now().hour
    if hour < 12:
        greeting = "Good Morning"
    elif hour < 17:
        greeting = "Good Afternoon"
    else:
        greeting = "Good Evening"

    # HOME
    if menu == "Home":
        st.markdown("<div style='text-align:center'>", unsafe_allow_html=True)

        if not st.session_state.animated:
            placeholder = st.empty()
            text = f" {greeting}, {user_name} "

            typed = ""
            for ch in text:
                typed += ch
                placeholder.markdown(f"# {typed} ")
                time.sleep(0.05)
            st.session_state.animated = True
        else:
            st.title(f"{greeting}, {user_name}")

        st.markdown(
            """
        ### 🚀 Plan • Organize • Achieve
        ✔ Add tasks  
        ✔ Track deadlines  
        ✔ Edit easily  
        ✔ Mark tasks as done  
        """
        )
        st.markdown("<br><br>", unsafe_allow_html=True)

        # ⬇️ ADD TASK BUTTON AT BOTTOM OF HOME PAGE
        if st.button("➕ Add Task", on_click=go_to, args=("Add Tasks",)):
            pass

        st.markdown("</div>", unsafe_allow_html=True)

    # ADD TASK
    if menu == "Add Tasks":
        i = st.session_state.current_task
        st.markdown(f"## ➕ Add Task {i}")

        # INPUTS FIRST (TOP)
        existing = st.session_state.tasks_data.get(i, {})

        if len(list(st.session_state.tasks_data.keys())) > 0:
            j = list(st.session_state.tasks_data.keys())[-1]
        else:
            j = 0

        task = st.text_input(
            "📝 Task Description", value=existing.get("task", ""), key=f"task_{i}"
        )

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

        if st.session_state.error:
            st.error(st.session_state.error)

        # ✅ BUTTONS LAST (BOTTOM)
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            if i > 1 and st.button("⬅ Previous"):
                st.session_state.tasks_data[i] = {
                    "task": task,
                    "deadline": deadline,
                    "priority": priority,
                    "reminder": "ON" if reminder == True else "OFF",
                }
                st.session_state.current_task -= 1
                st.session_state.error = ""
                st.rerun()

        with col2:
            if i < j and j > 1 and st.button("➡️ Next"):
                st.session_state.tasks_data[i] = {
                    "task": task,
                    "deadline": deadline,
                    "priority": priority,
                    "reminder": "ON" if reminder == True else "OFF",
                }
                st.session_state.current_task += 1
                st.session_state.error = ""
                st.rerun()

        with col3:
            if st.button("➕ Add"):
                if task.strip() == "":
                    st.session_state.error = "❌ Task cannot be empty"
                elif task in [
                    t["task"]
                    for idx, t in st.session_state.tasks_data.items()
                    if idx != i
                ]:
                    st.session_state.error = "❌ Duplicate task not allowed"
                else:
                    st.session_state.tasks_data[i] = {
                        "task": task,
                        "deadline": deadline,
                        "priority": priority,
                        "reminder": "ON" if reminder == True else "OFF",
                    }
                    st.session_state.current_task = j + 1
                    st.session_state.error = ""
                    st.rerun()

        with col4:
            if st.button("✅ Submit"):
                if task.strip() == "":
                    st.session_state.error = "❌ Task cannot be empty"
                elif task in [
                    t["task"]
                    for idx, t in st.session_state.tasks_data.items()
                    if idx != i
                ]:
                    st.session_state.error = "❌ Duplicate task not allowed"
                else:
                    st.session_state.tasks_data[i] = {
                        "task": task,
                        "deadline": deadline,
                        "priority": priority,
                        "reminder": "ON" if reminder == True else "OFF",
                    }

                    for t in st.session_state.tasks_data.values():
                        try:
                            cursor.execute(
                                f"INSERT INTO {user_table} (task, deadline, priority, reminder) VALUES (?, ?, ?,?)",
                                (
                                    t["task"],
                                    str(t["deadline"]),
                                    t["priority"],
                                    t["reminder"],
                                ),
                            )
                            cursor.execute(
                                f"INSERT INTO reminders (email, task, deadline, priority, reminder) VALUES (?,?,?,?,?)",
                                (
                                    user_mail,
                                    t["task"],
                                    str(t["deadline"]),
                                    t["priority"],
                                    t["reminder"],
                                ),
                            )
                        except:
                            pass

                    conn.commit()

                    st.session_state.submitted = True
                    st.session_state.tasks_data = {}
                    st.session_state.current_task = 1
                    st.session_state.error = ""
                    st.rerun()

                conn.commit()

        # SHOW SUCCESS MESSAGE
        if st.session_state.submitted:
            print("Added New Tasks ➕")

            st.success("Task added successfully 👍")
            st.session_state.submitted = False

        # ADD TASK BUTTON AT BOTTOM OF HOME PAGE
        if st.button("📋 My Tasks", on_click=go_to, args=("My Tasks",)):
            pass

    # MY TASKS
    if menu == "My Tasks":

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

    # MANAGE TASKS
    if menu == "Manage Tasks":

        st.markdown("## ✏️ Edit Tasks")

        cursor.execute(
            f"SELECT id, task, deadline, priority, reminder FROM {user_table} WHERE task_status=0"
        )
        rows = cursor.fetchall()

        if not rows:
            st.info("No task to edit.")
        else:
            for tid, task, deadline, priority, reminder in rows:
                with st.expander(f"✏️ Edit: {task}"):
                    new_task = st.text_input("Task", task, key=f"et_{tid}")
                    new_deadline = st.date_input(
                        "Deadline", date.fromisoformat(deadline), key=f"ed_{tid}"
                    )
                    new_priority = st.slider(
                        "Priority", 1, 5, priority, key=f"ef_{tid}"
                    )
                    new_reminder = st.checkbox(
                        "Email Reminder",
                        value=True if reminder == "ON" else False,
                        key=f"er_{tid}",
                    )

                    col1, col2 = st.columns(2)

                    with col1:
                        if st.button("💾 Update Task", key=f"up_{tid}"):
                            try:
                                cursor.execute(
                                    f"""
                                    UPDATE {user_table}
                                    SET task=?, deadline=?, priority=?, reminder=?
                                    WHERE id=?
                                """,
                                    (
                                        new_task,
                                        str(new_deadline),
                                        new_priority,
                                        "ON" if new_reminder == True else "OFF",
                                        tid,
                                    ),
                                )

                                cursor.execute(
                                    f"""
                                    UPDATE reminders
                                    SET task=?, deadline=?, priority=?, reminder=?
                                    WHERE email=? AND task=?
                                """,
                                    (
                                        new_task,
                                        str(new_deadline),
                                        new_priority,
                                        "ON" if new_reminder == True else "OFF",
                                        user_mail,
                                        task,
                                    ),
                                )

                                conn.commit()

                                st.info("✅ Task updated!")
                                print(f"Updated Task:{task} ✏️")

                            except sql.IntegrityError as e:
                                st.error("❌ Duplicate task not allowed")

                    with col2:
                        if st.button("🗑️ Delete Task", key=f"del_tid{tid}"):

                            @st.dialog("Confirm deletion:")
                            def confirm():
                                st.info("Are you sure to delete this task?")
                                st.caption("*This action cannot be undone.")

                                cancel, yes = st.columns(2)
                                with cancel:
                                    if st.button("❌Cancel"):
                                        st.rerun()

                                with yes:
                                    if st.button("🗑️Yes, delete"):
                                        print(f"Deleted Task:{task} 🗑️")

                                        cursor.execute(
                                            f"""
                                            delete from {user_table}
                                            WHERE id=?
                                        """,
                                            (tid,),
                                        )

                                        cursor.execute(
                                            f"""
                                            delete from reminders
                                            WHERE email=? AND task=?
                                        """,
                                            (user_mail, task),
                                        )

                                        conn.commit()
                                        st.success("✅ Task deleted!")
                                        st.rerun()

                            confirm()

    # Settings
    if menu == "Settings":

        st.markdown("## ⚙️ Settings")

        with st.expander("📋 User Details:"):
            new_username = st.text_input("Username:", user_name, key="new_username")
            new_email    = st.text_input("Email address:", user_mail, key="new_email")
            new_password = st.text_input("Password:", user_pass, type= "password",key="new_password")

        # with st.expander("📋 Preferences:"):
        



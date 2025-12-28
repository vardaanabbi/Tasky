import streamlit as st
import time
import sqlite3
from datetime import date

# DATABASE 
conn = sqlite3.connect("database.db", check_same_thread=False)
cursor = conn.cursor()

# FETCH USER EMAIL (STRING)
cursor.execute("SELECT email FROM Tasky_Users LIMIT 1")
row = cursor.fetchone()

cursor.execute("SELECT email, name FROM Tasky_Users LIMIT 1")
row = cursor.fetchone()

if not row:
    st.error("No user found in Tasky_Users table")
    st.stop()

user_mail = row[0]
user_name = row[1]

# CONVERT MAIL TO VALID TABLE NAME--------
user_table = user_mail.replace("@", "_").replace(".", "_")

#CREATE USER-SPECIFIC TASK TABLE 
cursor.execute(f"""
CREATE TABLE IF NOT EXISTS {user_table} (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task TEXT UNIQUE,
    deadline TEXT,
    difficulty INTEGER,
    done INTEGER DEFAULT 0
)
""")
conn.commit()

#SESSION STATE 
#SESSION STATE 
defaults = {
    "animated": False,
    "page": "Home",
    "current_task": 1,
    "tasks_data": {},
    "error": "",
    "submitted": False  
}


for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

#LAYOUT
st.markdown("""
<style>
.stApp { background: #ffffff; font-family: 'Inter', sans-serif; }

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
}

</style>
""", unsafe_allow_html=True)


# SIDEBAR 
st.sidebar.markdown("## 📊 Dashboard")
pages = ["Home", "Add Task", "My Tasks", "Edit Task"]

if "page" not in st.session_state:
    st.session_state.page = "Home"

menu = st.sidebar.radio(
    "",
    pages,
    index=pages.index(st.session_state.page)
)

st.session_state.page = menu


#Wish
from datetime import datetime

hour = datetime.now().hour

if hour < 12:
    greeting = "Good Morning"
elif hour < 17:
    greeting = "Good Afternoon"
else:
    greeting = "Good Evening"




# HOME 
if st.session_state.page == "Home":
    st.markdown("<div style='text-align:center'>", unsafe_allow_html=True)

    if not st.session_state.animated:
        placeholder = st.empty()
        text = f" {greeting}, {user_name} "

        typed = ""
        for ch in text:
            typed += ch
            placeholder.markdown(f"# {typed}")
            time.sleep(0.05)
        st.session_state.animated = True
    else:
        st.title(f"{greeting}, {user_name} ")


    st.markdown("""
    ### 🚀 Plan • Organize • Achieve
    ✔ Add tasks  
    ✔ Track deadlines  
    ✔ Edit easily  
    ✔ Mark tasks as done  
    """)
    # ⬇️ ADD TASK BUTTON AT BOTTOM OF HOME PAGE
    st.markdown("<br><br>", unsafe_allow_html=True)
    if st.button("➕ Add Task"):
       st.session_state.page = "Add Task"
       st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# ADD TASK
elif st.session_state.page == "Add Task":
    i = st.session_state.current_task
    st.markdown(f"## ➕ Add Task {i}")

    # INPUTS FIRST (TOP)
    existing = st.session_state.tasks_data.get(i, {})

    task = st.text_input(
        "📝 Task Description",
        value=existing.get("task", ""),
        key=f"task_{i}"
    )

    deadline = st.date_input(
        "📅 Deadline",
        value=existing.get("deadline", date.today()),
        min_value=date.today(),
        key=f"date_{i}"
    )

    difficulty = st.slider(
        "🔥 Difficulty",
        1, 5,
        value=existing.get("difficulty", 1),
        key=f"diff_{i}"
    )

    if st.session_state.error:
        st.error(st.session_state.error)

    # ✅ BUTTONS LAST (BOTTOM)
    col1, col2, col3 = st.columns(3)

    with col1:
        if i > 1 and st.button("⬅ Previous"):
            st.session_state.current_task -= 1
            st.session_state.error = ""
            st.rerun()

    with col2:
        if st.button("➕ Add"):
            if task.strip() == "":
                st.session_state.error = "❌ Task cannot be empty"
            elif task in [
                t["task"] for idx, t in st.session_state.tasks_data.items()
                if idx != i
            ]:
                st.session_state.error = "❌ Duplicate task not allowed"
            else:
                st.session_state.tasks_data[i] = {
                    "task": task,
                    "deadline": deadline,
                    "difficulty": difficulty
                }
                st.session_state.current_task += 1
                st.session_state.error = ""
                st.rerun()

    with col3:
        if st.button("✅ Submit"):
            if task.strip() == "":
                st.session_state.error = "❌ Task cannot be empty"
            elif task in [
                t["task"] for idx, t in st.session_state.tasks_data.items()
                if idx != i
            ]:
                st.session_state.error = "❌ Duplicate task not allowed"
            else:
                st.session_state.tasks_data[i] = {
                    "task": task,
                    "deadline": deadline,
                    "difficulty": difficulty
                }

                for t in st.session_state.tasks_data.values():
                    try:
                        cursor.execute(
                            f"INSERT INTO {user_table} (task, deadline, difficulty) VALUES (?, ?, ?)",
                            (t["task"], str(t["deadline"]), t["difficulty"])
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
           # 🎉 SHOW SUCCESS MESSAGE & REDIRECT BUTTON
    if st.session_state.submitted:
       st.success("🎉 Tasks added successfully!")

       if st.button("📋 My Tasks"):
        st.session_state.submitted = False
        st.session_state.page = "My Tasks"
        st.rerun()

# MY TASKS
elif st.session_state.page == "My Tasks":
    st.markdown("## 📋 My Tasks")

    cursor.execute(f"SELECT id, task, deadline, difficulty, done FROM {user_table}")
    rows = cursor.fetchall()

    if not rows:
        st.info("No tasks yet.")
    else:
        for tid, task, deadline, difficulty, done in rows:
            status = "✅ Done" if done else "⏳ Pending"
            st.markdown(f"""
            ### 📝 {task}
            **📅 Deadline:** {deadline}  
            **🔥 Difficulty:** {difficulty}  
            **📌 Status:** {status}
            """)

            if not done:
                if st.button("✔ Mark as Done", key=f"done_{tid}"):
                    cursor.execute(f"UPDATE {user_table} SET done=1 WHERE id=?", (tid,))
                    conn.commit()
                    st.rerun()
            st.divider()

# EDIT TASK
elif st.session_state.page == "Edit Task":
    st.markdown("## ✏️ Edit Tasks")

    cursor.execute(f"SELECT id, task, deadline, difficulty FROM {user_table} WHERE done=0")
    rows = cursor.fetchall()

    if not rows:
        st.info("No editable tasks available.")
    else:
        for tid, task, deadline, difficulty in rows:
            with st.expander(f"✏️ Edit: {task}"):
                new_task = st.text_input("Task", task, key=f"et_{tid}")
                new_deadline = st.date_input("Deadline", date.fromisoformat(deadline), key=f"ed_{tid}")
                new_diff = st.slider("Difficulty", 1, 5, difficulty, key=f"ef_{tid}")

                if st.button("💾 Update Task", key=f"up_{tid}"):
                    try:
                        cursor.execute(f"""
                            UPDATE {user_table}
                            SET task=?, deadline=?, difficulty=?
                            WHERE id=?
                        """, (new_task, str(new_deadline), new_diff, tid))
                        conn.commit()
                        st.success("✅ Task updated!")
                        st.rerun()
                    except:
                        st.error("❌ Duplicate task not allowed")
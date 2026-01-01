import streamlit as st
from datetime import datetime, date
import time

if "animated" not in st.session_state:
    st.session_state.animated = False
if "menu" not in st.session_state:
    st.session_state.menu = "Add Tasks"
if "current_task" not in st.session_state:
    st.session_state.current_task = 1
if "tasks_data" not in st.session_state:
    st.session_state.tasks_data = {}
if "submitted" not in st.session_state:
    st.session_state.submitted = False
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False


PAGE_ID = "home"
if "last_page" not in st.session_state:
    st.session_state.last_page = None
if st.session_state.last_page != PAGE_ID:
    st.session_state.last_page = PAGE_ID


user_name=st.session_state.user_name

# Wish
hour = datetime.now().hour
if hour < 12:
    greeting = "Good Morning"
elif hour < 17:
    greeting = "Good Afternoon"
else:
    greeting = "Good Evening"

if not st.session_state.animated:
    st.empty()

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
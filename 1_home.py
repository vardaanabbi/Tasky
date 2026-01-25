import streamlit as st
from streamlit_extras.stylable_container import stylable_container
from database import database_connection
from datetime import datetime
import time

conn=database_connection()
cursor=conn.cursor()

if "animated" not in st.session_state:
    st.session_state.animated = False
if "current_task" not in st.session_state:
    st.session_state.current_task = 1
if "tasks_data" not in st.session_state:
    st.session_state.tasks_data = {}
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False
if "all_tasks" not in st.session_state:
    st.session_state.all_tasks = []
if "generated" not in st.session_state:
    st.session_state.generated = ("","")
if "change" not in st.session_state:
    st.session_state.change = False
if "delete_selected" not in st.session_state:
    st.session_state.delete_selected={}
if "multi_del" not in st.session_state:
    st.session_state.multi_del=False
if "flag0" not in st.session_state:
    st.session_state.flag0=False
if "submitted" not in st.session_state:
    st.session_state.submitted=False

PAGE_ID = "home"
if "last_page" not in st.session_state:
    st.session_state.last_page = None
if st.session_state.last_page != PAGE_ID:
    st.session_state.last_page = PAGE_ID

def stream_greet(text, delay : float = 0.05):
    for word in text :
        for letters in word :
            yield letters
            time.sleep(delay)
        yield " "

user_name=st.session_state.user_name
user_mail =st.session_state.user_mail
user_table = user_mail.replace("@", "_").replace(".", "_")

# Wish
time_in_hour = datetime.now().hour
if 4 <= time_in_hour < 12:
    greeting = "Good" + " " + "Morning"
    
elif 12 <= time_in_hour <= 15 :
    greeting = "Good" + " " + "Afternoon"
else:
    greeting = "Good" + " " + "Evening"

if st.session_state.animated:
    text =[greeting , user_name] 
    st.write_stream(stream_greet(text))

    st.session_state.animated = False
else:
    text = [greeting , user_name]
    st.write_stream(stream_greet(text))

st.markdown(
    """
### :material/cannabis:  Plan • Organize • Achieve
✔ Add tasks  
✔ Track deadlines  
✔ Edit easily  
✔ Mark tasks as done  
"""
)

cursor.execute(f"SELECT task_status from {user_table}")
data=cursor.fetchall()

total=0
completed=0
for i in data:
    total+=1
    if i[0]==1:
        completed+=1

progress=1
col1,col2,col3=st.columns([1,3,1])

st.markdown("""
    <style>
        .stProgress>div>div>div>div{
        background-color:#0aff95;
        }
            
        .stProgress>div>div>div{
        background-color:grey;
        }

    </style>
""",unsafe_allow_html=True)
        
            
with col2:
    if total !=0:
        progress=completed/total
        st.progress(value=progress,text=f"Progress till now: {int(progress*100)}%",width=300)
        if int(progress)==1 :
            "Woohoo!! You are done with all the tasks :material/person_celebrate:"
        else:
            f"Let's finish the pending task , {user_name} :material/trophy:"
    else :
        st.header(f"Let's Get Started {user_name} :material/trophy: ")

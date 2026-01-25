import streamlit as st
from streamlit_extras.stylable_container import stylable_container
from dotenv import load_dotenv
import os
import ollama 
from database import database_connection
from datetime import datetime
import time


# def generate_response():
#     response = ollama.chat("gpt-oss:120b-cloud" , stream=True , messages=st.session_state.messages)
    # with st.chat_message("user" , width="content") :
    #                         st.write("wait for some time", prompt)
                                # with st.spinner("Generating Response"):
                                #     time.sleep(1.5)
                                #     result = ollama.chat("gpt-oss:120b-cloud" , messages= st.session_state.messages)
                                #     response = result["message"]["content"]
# if "start_AI" not in st.session_state :
#     st.session_state.start_AI = False

if "messages" not in st.session_state :
    st.session_state.messages = []
if "generate" not in st.session_state :
    st.session_state.generate = False

# if "generated_chat" not in st.session_state :
#     st.session_state.generated_chat = []

# if "user_chat" not in st.session_state :
#     st.session_state.user_chat = "" 

# if "chat_history" not in st.session_state :
#     st.session_state.chat_history = []



def stream_data(text , delay:float=0.02):
    for word in text.split()  :
        yield word + " "
        time.sleep(delay)
# load_dotenv()

# API_KEY=os.getenv("GEMINI_API_KEY")

# if not API_KEY:
#     raise RuntimeError("GEMINI_API_KEY is missing. Check your .env file.")

# genai.configure(api_key=API_KEY)
# model=genai.GenerativeModel('gemini-2.0-flash')

st.title(":material/graph_5: AI powered Task roadmaps")
st.caption(":material/robot_2: AI powered roadmaps are here to help you complete your task.")

PAGE_ID = "roadmap"
if "last_page" not in st.session_state:
    st.session_state.last_page = None
if st.session_state.last_page != PAGE_ID:
    st.session_state.last_page = PAGE_ID

conn = database_connection()
cursor = conn.cursor()

user_mail = st.session_state.user_mail
user_table = user_mail.replace("@", "_").replace(".", "_")

cursor.execute(f"SELECT task,deadline,priority,task_status FROM {user_table} WHERE task_status=0")
data=cursor.fetchall()

tasks_data={}

def task_category(deadline , task_status):
    if task_status == 1 :
        return "Completed"
    if task_status == -1:
        return "Pending"
    
    deadline_date = datetime.strptime(deadline , "%Y-%m-%d")
    now = datetime.now()
    time_left = deadline_date - now

    if time_left.total_seconds() <= 86400 :
        return"Urgent"
    if time_left.total_seconds() > 86400 :
        return "Upcoming"

for row in data:
    tasks_data[row[0]]={
        "deadline":row[1],
        "priority": row[2],
        "task_status":row[3]
    }

selected=st.selectbox("Choose task for Roadmap:",options= list(tasks_data.keys()),index=None,placeholder="Select a task",width=250)


if selected:
    left, right = st.columns([1, 2])
    with left:
        if not st.session_state.dark:
            st.markdown(f"""
            <div style="
                background-color:#FFFFFF;
                padding:20px;
                border-radius:14px;
                box-shadow:0 6px 16px rgba(0,0,0,0.08);
            ">
                <h4 style="color:#2563EB;">📌 Task Details</h4>
                <p><strong>Task:</strong> {selected}</p>
                <p><strong>Deadline:</strong> {datetime.strptime(tasks_data[selected]["deadline"],"%Y-%m-%d").strftime('%d %b, %Y')}</p>
                <p><strong>Priority:</strong> {"High" if tasks_data[selected]["priority"]>3 else "Medium" if tasks_data[selected]["priority"]==3 else "Low"}</p>
                <p><strong>Status:</strong>
                    <span style="
                        background:#FEF3C7;
                        color:#92400E;
                        padding:4px 10px;
                        border-radius:999px;
                        font-weight:600;
                    ">
                        {task_category(tasks_data[selected]["deadline"],tasks_data[selected]["task_status"])}
                    </span>
                </p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div style="
                background-color:#000000;
                padding:20px;
                border-radius:14px;
                box-shadow:0 6px 16px rgba(0,0,0,0.08);
                border: 2px solid white;
            ">
                <h4 style="color:#2563EB;">📌 Task Details</h4>
                <p><strong>Task:</strong> {selected}</p>
                <p><strong>Deadline:</strong> {datetime.strptime(tasks_data[selected]["deadline"],"%Y-%m-%d").strftime('%d %b, %Y')}</p>
                <p><strong>Priority:</strong> {"High" if tasks_data[selected]["priority"]>3 else "Medium" if tasks_data[selected]["priority"]==3 else "Low"}</p>
                <p><strong>Status:</strong>
                    <span style="
                        background:#FEF3C7;
                        color:#92400E;
                        padding:4px 10px;
                        border-radius:999px;
                        font-weight:600;
                    ">
                        {task_category(tasks_data[selected]["deadline"],tasks_data[selected]["task_status"])}
                    </span>
                </p>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        if st.session_state.dark:
            with stylable_container(
            "generate_button",
            css_styles="""
                button {
                background-color: grey;  
                color: black;                
                font-size: 16px;
                font-weight: 1000;
                height : 10px;
                border-radius: 10px;
                padding: 10px 24px;
                border: 4px;
                border-color: black;
                }

                div[data-testid="stSidebar"] .stButton> button:hover {
                background-color: green !important;
                color: black !important;
                }
            """
            ):
                if st.button(" :material/lightning_stand: Generate Roadmap"):
                    if tasks_data[selected]["task_status"] ==1:
                        st.session_state.generated=("True","")
                    else:
                        st.session_state.generated=("True","True")
                    st.rerun()
        else:
            if st.button(":material/lightning_stand: Generate Roadmap"):
                if tasks_data[selected]["task_status"] ==1:
                    st.session_state.generated=("True","")
                else:
                    st.session_state.generated=("True","True")
                st.rerun()
   
    with right:
        if st.session_state.generated[0]:
            if st.session_state.generated[1]:
                # st.session_state.generated=("","")

                st.markdown(f"""
                    <div style="
                        background-color:#FFFFFF;
                        padding:24px;
                        border-radius:16px;
                        box-shadow:0 6px 16px rgba(0,0,0,0.08);
                    ">
                        <h4 style="color:#2563EB;">🌍 Roadmap</h4>
                    </div>
                    """, unsafe_allow_html=True)
                st.space("small")
                st.header(":blue-badge[Set a context for your Task]" , help="include specific details about your task for better response")
                context = st.chat_input(" Give some context about your task ")
                if context :
                    st.session_state.generate = True
                    if st.session_state.generate : 
                        prompt = f''' 
                        
    Most important instruction for you is that check if {context} and {tasks_data[selected]} matches ? . if they match only 
    then give a proper response otherwise reply : your context does not matches with the task you want roadmap for . 
    dont tell anything else than this and do not mention this instruction anywhere while responding . keep it is mind 
                        
    You are an expert project planner and task manager .
    Forget each and every conversation which happened before with you to clear every past context set about me and 
    Create a short and clear step by step roadmap : 
    organize the task in phases as per the deadline provided , there should be some practical 
    and doable actions regarding the task . Be concise . create a nice and practically achievable roadmap for 
    the task {tasks_data[selected]} with context : {context} and deadline {tasks_data[selected]["deadline"]} and 
    priority of task is {tasks_data[selected]["priority"]}
    on a scale of 1 to 5 . it should be under 500 words strictly . 
                        
                        '''
                        with st.chat_message("assistant" , width="content" ) :
                            with st.spinner("Generating Response"):
                                time.sleep(1)
                                response = ollama.chat("gpt-oss:120b-cloud" , messages=[{"role" : "user" , "content" : prompt}])
                            
                                roadmap = response["message"]["content"]
                                st.write((roadmap))

                
            else:
                st.markdown("""
                <div style="
                    background-color:#FFFFFF;
                    padding:24px;
                    border-radius:16px;
                    box-shadow:0 6px 16px rgba(0,0,0,0.08); text-align:center;">
                    Task already completed
                </div>
                """, unsafe_allow_html=True)
                st.session_state.generated=("","")


# <div style="border-left:3px solid #CBD5E1; padding-left:16px;">
# <div style="margin-bottom:18px;">
#     <strong>Step 1:</strong><br>
#     Understand requirements and plan authentication flow
# </div>
# <div style="margin-bottom:18px;">
#     <strong>Step 2:</strong><br>
#     Design database schema for users and sessions
# </div>
# <div style="margin-bottom:18px;">
#     <strong>Step 3:</strong><br>
#     Implement login and signup logic with validation
# </div>
# <div>
#     <strong>Step 4:</strong><br>
#     Test authentication and handle edge cases
# </div>
# </div>    
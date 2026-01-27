import streamlit as st
from streamlit_extras.stylable_container import stylable_container
from database import *
import time 
import re 
import random 
from Email_reminder import send_email_otp 
from dotenv import load_dotenv
import os 

load_dotenv()
email_pass = os.getenv("server_email_pass")

server_email_add="Tasky3679@gmail.com"
server_email_pass= email_pass

conn = database_connection()
cursor = conn.cursor()

st.set_page_config(page_title="TASKY", page_icon="✅", layout="wide")

# ---------------- SESSION INIT ----------------
if "otp_sent" not in st.session_state :
    st.session_state.otp_sent = False
if "otp" not in st.session_state :
    st.session_state.otp = None
if "otp_verified" not in st.session_state :
    st.session_state.otp_verified = False
if "finally_sign_up" not in st.session_state :
    st.session_state.finally_sign_up = False
if "user_name" not in st.session_state:
    st.session_state.user_name = None
if "user_mail" not in st.session_state:
    st.session_state.user_mail = None
if "user_pass" not in st.session_state:
    st.session_state.user_pass = None
if "show_login" not in st.session_state:
    st.session_state.show_login = False
if "show_logout" not in st.session_state:
    st.session_state.show_logout = False
if "signup_done" not in st.session_state:
    st.session_state.signup_done = False
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "reset" not in st.session_state:
    st.session_state.reset = False
if "reseted" not in st.session_state:
    st.session_state.reseted=False
if "dark" not in st.session_state:
    st.session_state.dark = False
if "flag" not in st.session_state:
    st.session_state.flag = False
if "animated" not in st.session_state:
    st.session_state.animated = False
if "flag_focus" not in st.session_state:
    st.session_state.flag_focus=False
if "focus" not in st.session_state:
    st.session_state.focus = False

pages = {
    "": [
        st.Page("1_home.py", title="Home", icon=":material/home:"),
        st.Page("3_roadmap.py", title="Roadmap", icon=":material/eco:"),
        st.Page("4_College_Mode.py" , title = "PEC Mode" , icon= ":material/school:") ,
        st.Page("5_focus_mode.py",title="Focus Mode",icon=':material/computer:'),
        st.Page("6_codeforces.py",title="Practice Mode",icon=':material/target:'),
        st.Page("7_settings.py", title="Settings", icon=":material/settings:"),
        st.Page("8_about_us.py", title="About", icon=":material/info:"),
    ],
    "Dashboard": [
        st.Page("2a_my_task.py", title="My Tasks"),
        st.Page("2b_add_task.py", title="Add Task"),
        st.Page("2c_manage_task.py", title="Manage Tasks"),
    ],
}

if st.session_state.dark:
    st.markdown(
    """
    <style>
    .stApp { background: black ; font-family: 'Inter', sans-serif; color:white;}
    """,
        unsafe_allow_html=True,
    )
else:
    st.markdown(
        """
    <style>
    .stApp { background: #F8FAFC ; font-family: 'Inter', sans-serif; color:black;}
    </style>
    """,
        unsafe_allow_html=True,
    )

def logout():
    user_name=st.session_state.user_name
    user_mail = st.session_state.user_mail
    print(f"logout\t: {user_name} , {user_mail}")
    st.toast("Logging out... :material/logout: !",duration=2)
    time.sleep(2)
    st.session_state.clear()
    st.navigation([st.Page("app.py", title="Login")])

if st.session_state.reset:
    @st.dialog("Reset Password")
    def reset_dialog():
        st.session_state.reseted=False
        reset_email = st.text_input("Enter Registered email :").strip()
        new_pass = st.text_input("Enter a new Password :", type="password")
        confirm_pass = st.text_input("Confirm Password :", type="password")

        if st.button(label="Resest Password" ,shortcut="Enter" ):
            if new_pass != confirm_pass:
                st.error("Passwords do not match :material/sentiment_very_dissatisfied:")
            else:
                if reset_pass(reset_email, new_pass):
                    st.toast("Password Reset successfully :material/sentiment_satisfied: , Please Login ")
                    time.sleep(1)
                    st.session_state.reset = False
                    st.session_state.reseted = True
                    st.rerun()
                else:
                    st.error("Incorrect Email ! Please enter a valid registered Email ")

    reset_dialog()

if st.session_state.show_login:
    @st.dialog("Welcome Back")
    def login_popup():
        tab1, tab2 = st.tabs(["New User", "Existing User"])

        with tab1:
            st.warning(" :material/warning: do not use a restricted internet connection like PEC wifi as it blocks the SMTP server required for sending OTP'S ")
            name = st.text_input("Name", key="name", type="default")
            email = st.text_input("Email", key="sign-up_email" , help="Enter a valid :blue[**Gmail**] ID for OTP .")
            email_form = r"^[a-zA-Z0-9._7%+-]+@[a-zA-Z0-9,-]+\.[a-zA-Z]{2,}$"
            password = st.text_input("Password", type="password", key="sign-up_pass")
            secured_pass = hash_pass(password)
            verify = re.fullmatch(email_form , email)
            if ( name and name.strip() ) and ( email and email.strip())  and ( password and password.strip()) :
                if verify :
                        if st.button(label="Verify Email" , type="primary") :
                            st.session_state.otp_sent = True
                            if st.session_state.otp_sent : 
                                st.session_state.otp = random.randint(1000,9999)
                                try :
                                    st.toast("A 4-Digit OTP has been sent to your Email for verification" , duration=3)
                                    send_email_otp(email)
                                except Exception:
                                    st.error(" no such email found ! , Enter a valid email ")  
                                else :
                                    st.session_state.otp_sent = False
                                    st.session_state.otp_verified = True

                        if not st.session_state.otp_sent and st.session_state.otp_verified :
                            st.session_state.otp_user = st.text_input("**Enter the 4-digit OTP for email verification**")
                            if (st.session_state.otp_user).split() :
                                if st.session_state.otp_user == str(st.session_state.otp) :
                                    st.toast("Email Verified")
                                    if st.button(label="Sign-Up" , shortcut="Enter") :
                                        st.session_state.finally_sign_up = True
                                        if st.session_state.finally_sign_up :
                                            if signup(name, email, secured_pass ) : 
                                                print(f"signup\t: {name},{email.strip()}")
                                                st.toast("Account Created Successfully ! Please Sign In under Existing User Tab .", icon="✅")
                                                st.session_state.signup_done = True
                                                st.session_state.otp_verified = False
                                            else:
                                                st.error("User Already Exists , Please Sign In under Existing User Tab !")
                                                st.session_state.finally_sign_up = False
                                                st.session_state.otp_verified = False
                                else :
                                    st.error("Wrong OTP")
                            else :
                                st.toast("Please Enter the 4-digit OTP sent to your email" , duration=3)

                else :
                    st.error("Please enter a Valid Email !")
            else :
                if st.button(label="Verify Email" , type="primary") :
                    st.error("Please Enter the details first ")

        with tab2:
            if st.session_state.signup_done:
                st.info("Please Login using your new account")
                st.session_state.signup_done = False
            email = st.text_input("Email", key="login_email")
            password = hash_pass(st.text_input("Password", type="password", key="login_pass"))
            
            if st.button(label="Sign-In" , shortcut="Enter"):
                user = login(email, password)

                if user:
                    print(f"login\t: {user[1]} , {email.strip()}")
                    st.success("Signed In Successfully :material/check_circle:")
                    st.session_state.user_name = user[1]
                    st.session_state.user_mail = user[2]
                    st.session_state.user_pass = user[3]
                    st.session_state.logged_in = True
                    st.session_state.show_login = False
                    st.session_state.animated = True

                    user_mail = st.session_state.user_mail
                    user_table = user_mail.replace("@", "_").replace(".", "_")

                    cursor.execute(
                        f"""
                    CREATE TABLE IF NOT EXISTS {user_table} (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        task TEXT UNIQUE,
                        deadline TEXT,
                        priority INTEGER,
                        task_status INTEGER DEFAULT 0,
                        reminder TEXT DEFAULT OFF,
                        custom_reminder TEXT 
                    )
                    """
                    )
                    conn.commit()
                    st.rerun()
                else:
                    st.error("Invalid Email or Password")

            if st.button("Forgot Password ?"):
                st.session_state.show_login = False
                st.session_state.reset = True
                st.session_state.reseted=True
                st.rerun()

    login_popup()
         
if st.session_state.show_logout:
    @st.dialog("Confirm Logout:")
    def confirm():
        st.info("Are you sure to Logout?")

        cancel, yes = st.columns(2)
        with cancel:
            if st.button(":material/cancel: Cancel"):
                st.session_state.show_logout = False
                st.rerun()

        with yes:
            if st.button(":material/logout: Yes, Logout"):

                st.session_state.show_logout = False
                logout()

    confirm()

def app():
    st.markdown(
        """
    <style>
    .stApp { background: #F8FAFC ; font-family: 'Inter', sans-serif; }

    h1 { font-size: 52px !important; font-weight: 900; color: #2563eb; }
    h2 { font-size: 32px; font-weight: 800; }
    h3 { font-size: 26px; font-weight: 700; }
    label { font-size: 22px; font-weight: 700; }
    </style>
    """,
        unsafe_allow_html=True,
    )
    
    st.title("✅TASKY")
    st.caption("Plan Smart . Finish Faster")

    st.markdown("")

    st.markdown(
        """
    <h1 style= 'margin-bottom: 6px; font-weight: Bold;'>PRIORITIZE WHAT</h1>
    <h1 style= 'margin-top: 6px; color: blue; font-weight: Bold;'>MATTERS MOST.</h1>""",
        unsafe_allow_html=True,
    )

    st.write(
        "### :grey[ Smart Task prioritizer powered by deadline urgency "
        "and intensity levels . Get automatic prioritization , visual roadmaps and email "
        "reminders to stay on top of your work.]"
    )

    st.markdown(
        """
    <style>
    /* Target all Streamlit buttons */
    div.stButton > button {
        background-color: #2563eb;   /* Blue background */
        color: white;               
        font-size: 16px;
        font-weight: 600;
        border-radius: 10px;
        padding: 10px 24px;
        border: none;
    }


    div.stButton > button:hover {
        background-color: #1d4ed8;
        color: white;
    }
    </style>
    """,
        unsafe_allow_html=True,
    )

    if st.button("Sign-Up/Sign-In"):
        st.session_state.show_login = True
        st.rerun()

    st.image(
        "https://imgs.search.brave.com/7tzPh-SwK6fXjCzdSftWXJ0rds7hfcsMLpnkaHLmq68/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly9nbG9h/dC5jb20vd3AtY29u/dGVudC91cGxvYWRz/L3NodXR0ZXJzdG9j/a18yNDU1MjM5NTY5/LmpwZw",
        width=800,
    )

    st.markdown(
        "<p style = 'texalign: center; font-family: Times New Roman ; font-size: 35px; font-weight: Bold'>Everything you need to Stay Organized</p>",
        unsafe_allow_html=True,
    )
    st.markdown(
        "<p style = 'text-align: center; font-family: Times New Roman ; font-size: 22px; color: gray'> Powerful features designed for productivity professionals</p>",
        unsafe_allow_html=True,
    )

    st.markdown("_ _ _")

    st.markdown(
        """
    <style>
    .feature-card {
        text-align: left;
        padding: 30px 20px;
                width: 100%;
    }

    .feature-icon {
        font-size: 36px;
        margin-bottom: 12px;
    }

    .feature-title {
        font-size: 18px;
        font-weight: 700;
        margin-bottom: 8px;
    }

    .feature-desc {
        font-size: 14px;
        color: #6b7280;
    }
    </style>
    """,
        unsafe_allow_html=True,
    )

    # Create 4 columns
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            """
        <div class="feature-card">
            <div class="feature-icon">🎯</div>
            <div class="feature-title">Smart Prioritization</div>
            <div class="feature-desc">
                Automatic task ranking based on deadline urgency and intensity levels
            </div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
        <div class="feature-card">
            <div class="feature-icon">📅</div>
            <div class="feature-title">Visual Roadmap</div>
            <div class="feature-desc">
                Timeline view showing all your tasks in a Gantt-style layout
            </div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            """
        <div class="feature-card">
            <div class="feature-icon">📧</div>
            <div class="feature-title">Email Reminders</div>
            <div class="feature-desc">
                On-demand email notifications to keep you on track
            </div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    with col4:
        st.markdown(
            """
        <div class="feature-card">
            <div class="feature-icon">📈</div>
            <div class="feature-title">Progress Tracking</div>
            <div class="feature-desc">
                Real-time statistics and insights on your task completion
            </div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    st.markdown("_ _ _")
    st.markdown(
        "<p style = 'text-align: left; font-family: Times New Roman; font-size: 30px; font-weight: Bold'>Ready to Take Control of Your Tasks ?</p>",
        unsafe_allow_html=True,
    )
    st.write(
        "<p style = 'text-align: right ; font-family: Times New Roman ; font-color: gray; font-size: 20px '>Join professionals who prioritize effectively and get more done</p>",
        unsafe_allow_html=True,
    )
    st.markdown("")

    col5, col6, col7 = st.columns([1, 2, 1])

    with col6:
        if st.button("### **Start Prioritizing Today**", width=300):
            st.session_state.show_login = True
            st.rerun()

    Create_Users()

# ---------------- AUTHENTICATED APP ----------------
def nav_bar():
    nav = st.navigation(pages, position="sidebar")
    nav.run()

    with st.sidebar:
        # if not st.session_state.flag:
        #     if st.toggle("Dark Mode"):
        #         print("dark: on")
        #         st.session_state.flag = True
        #         st.session_state.dark = True
        #         st.rerun()
        # else:
        #     if not st.toggle("Dark Mode"):
        #         print("dark: off")
        #         st.session_state.flag = False
        #         st.session_state.dark = False
        #         st.rerun()

        if not st.session_state.flag_focus:
            if st.toggle("Focus Mode"):
                print("focus: on")
                st.session_state.flag_focus = True
                st.session_state.focus = True
                st.rerun()
        else:
            if not st.toggle("Focus Mode"):
                print("focus: off")
                st.session_state.flag_focus = False
                st.session_state.focus = False
                st.rerun()

        with stylable_container(
            "red",
            css_styles="""
                button {
                background-color: red;  
                color: white;                
                font-size: 16px;
                font-weight: 1000;
                height : 10px;
                border-radius: 10px;
                padding: 10px 24px;
                border: 4px;
                border-color: black;
                }
                button:hover {
                background-color: red !important;
                color:white;
                transform: translateY(-1px);
                box-shadow: 0 4px 8px rgba(0,0,0,0.4)
                color: black !important;
                }
            """
        ):
            st.button("Logout",on_click=logout)


if st.session_state.logged_in:
    nav_bar()
else:
    app()

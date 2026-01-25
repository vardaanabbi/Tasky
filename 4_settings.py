import streamlit as st
from database import database_connection
import re 
import random
from Email_reminder import send_email
import time
conn = database_connection()
cursor = conn.cursor()

user_name = st.session_state.user_name
user_mail = st.session_state.user_mail

user_table = user_mail.replace("@", "_").replace(".", "_")

if "otp_sent" not in st.session_state :
    st.session_state.otp_sent = False

if "otp" not in st.session_state :
    st.session_state.otp = None

if "otp_verified" not in st.session_state :
    st.session_state.otp_verified = False

if "email_toast" in st.session_state:
    st.toast(st.session_state["email_toast"])
    del st.session_state["email_toast"]

if "name_toast" in st.session_state:
    st.toast(st.session_state["name_toast"])
    del st.session_state["name_toast"]

# Settings
col1, col2, col3, col4 = st.columns(4)


def logout():
    st.session_state.clear()
    st.navigation([st.Page("app.py", title="Login")])


with col1:
    st.markdown("## :material/settings: Settings")

with col4:
    if st.button("Delete account"):

        @st.dialog("Confirm account deletion:")
        def confirm():
            st.warning("Are you sure you want to delete your account?")
            st.caption("*This action cannot be undone.")

            cancel, yes = st.columns(2)
            with cancel:
                if st.button(":material/cancel: Cancel"):
                    st.rerun()

            with yes:
                if st.button(":material/delete: Delete"):
                    print(f"Deleted Account: {user_name},{user_mail} :material/delete:")

                    cursor.execute(
                        f"""
                        delete from Tasky_Users
                        WHERE email=?
                    """,
                        (user_mail,),
                    )

                    cursor.execute(
                        f"""
                        drop table {user_table}
                    """
                    )

                    cursor.execute(
                        f"""
                        delete from reminders
                        WHERE email=?
                    """,
                        (user_mail,),
                    )
                    conn.commit()
                    st.warning(":material/check_circle: Account deleted!")
                    st.session_state.logged_in = False
                    logout()
                    st.rerun()

        confirm()

with st.expander(":material/account_circle: Account Details:" , width=500 ,  expanded=False):
    cola, colb = st.columns([0.8, 0.2])
    with cola:
        st.write("Name:", user_name)
        st.write("Email address:", user_mail)

    with colb:
        if st.button("Change"):
            if not st.session_state["change"]:
                st.session_state["edit_mode"] = True
                st.session_state["change"] = True
            else:
                st.session_state["edit_mode"] = False
                st.session_state["change"] = False

        with cola:
            if st.session_state.get("edit_mode"):
                st.session_state["new_name"] = st.text_input("New name:")
                st.session_state["new_email"] = st.text_input("New Email address" , help="Enter a valid :blue[**Gmail**] ID for OTP .")
                email_form = r"^[a-zA-Z0-9._7%+-]+@[a-zA-Z0-9,-]+\.[a-zA-Z]{2,}$"
                verify = re.fullmatch(email_form , st.session_state["new_email"])
                if (st.session_state["new_name"] and st.session_state["new_name"].split()) and (st.session_state["new_email"] and st.session_state["new_email"].split()) :
                    if verify :
                        if st.button(label="Verify Email" , shortcut="Enter" , type="primary") :
                            st.session_state.otp_sent = True
                            if st.session_state.otp_sent : 
                                if st.session_state["new_name"] == user_name or st.session_state["new_email"] == user_mail : 
                                    st.error("Please Enter a different name or email")
                                  
                                else :
                                    st.session_state.otp = random.randint(1000,9999)
                                    st.toast("A 4-Digit OTP has been sent to your Email for verification" , duration=3)
                                    send_email(st.session_state["new_email"])
                                    st.session_state.otp_sent = False
                                    st.session_state.otp_verified = True


                        if not st.session_state.otp_sent and st.session_state.otp_verified :
                            st.session_state.otp_user = st.text_input("**Enter the 4-digit OTP for email verification**")
                            if (st.session_state.otp_user).split() :
                                if st.session_state.otp_user == str(st.session_state.otp) :
                                    st.toast("Email Verified")

                                    if st.button(":material/change_circle: Change Credentials"):
                                        # if st.session_state.new_email != "":
                                            
                                            try :
                                                new_user_table = st.session_state.new_email.replace(
                                                "@", "_"
                                                ).replace(".", "_")
                                                cursor.execute(
                                                    "UPDATE Tasky_Users SET email=? where email=?",
                                                    (st.session_state.new_email, user_mail),
                                                )
                                                cursor.execute(
                                                    f"ALTER TABLE {user_table} RENAME TO {new_user_table}"
                                                )
                                                cursor.execute(
                                                    f"UPDATE reminders SET email=? WHERE email=?",
                                                    (st.session_state.new_email, user_mail),
                                                )
                                                cursor.execute(
                                                    "UPDATE Tasky_Users SET name=? where email=?",
                                                    (st.session_state.new_name, st.session_state.user_mail),
                                                )                                               
                                                conn.commit()
                                                
                                            except Exception as e:
                                                st.error("Please Enter a different name or email !" )

                                            else :
                                                print("Updated new email",st.session_state.new_email)
                                                st.session_state["email_toast"] = "Email changed successfully :material/check:"
                                                st.session_state.user_mail = st.session_state.new_email
                                                print("Updated new name",st.session_state.new_name)
                                                st.session_state["name_toast"] = "Name is changed successfully :material/check:"
                                                st.session_state.user_name = st.session_state.new_name
                                                time.sleep(0.5)
                                                st.session_state["edit_mode"] = False
                                                st.rerun()
                                else :
                                    st.error("Wrong OTP !")
                                        # if st.session_state.new_name != "":

                                            # try : 
                                            #     cursor.execute(
                                            #         "UPDATE Tasky_Users SET name=? where email=?",
                                            #         (st.session_state.new_name, st.session_state.user_mail),
                                            #     )
                                            #     conn.commit()
                                            # except Exception as e :
                                            #     st.error("Please Enter a different name !")
                                            
                                            # else : 
                                                # print("Updated new name",st.session_state.new_name)
                                                # st.session_state["name_toast"] = "Name is changed successfully 👍"
                                                # st.session_state.user_name = st.session_state.new_name

                                                # st.session_state["edit_mode"] = False
                    else : 
                        st.warning(":material/warning: Please Enter a Valid Email !")
                else :
                    if st.button(label="Verify Email" , shortcut="Enter" , type="primary") :
                        st.error("Enter the Details First !")                        
                                        # st.rerun()
                

""
""
"**This is how your Task Rating is calculated:**"
st.latex(r'''
         Task Rating=
        \left(\frac{Priority*60 + \frac{1}{Timeleft}*40}{100}\right)
    ''')       
for i in range(4):
    st.write("")
st.markdown(r":material/warning: Please note that Task Rating is a ombined outcome of priority and deadline set for the task , 60% dependent on  priority and 40% dependent on the deadline" )
       
# with st.expander("📋 Preferences:"):

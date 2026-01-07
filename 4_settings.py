import streamlit as st
from database import database_connection

conn = database_connection()
cursor = conn.cursor()

user_name = st.session_state.user_name
user_mail = st.session_state.user_mail

user_table = user_mail.replace("@", "_").replace(".", "_")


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
    st.markdown("## ⚙️ Settings")

with col4:
    if st.button("Delete account"):

        @st.dialog("Confirm account deletion:")
        def confirm():
            st.warning("Are you sure you want to delete your account?")
            st.caption("*This action cannot be undone.")

            cancel, yes = st.columns(2)
            with cancel:
                if st.button("❌Cancel"):
                    st.rerun()

            with yes:
                if st.button("🗑️ Delete"):
                    print(f"Deleted Account: {user_name},{user_mail} 🗑️")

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
                    st.warning("✅ Account deleted!")
                    st.session_state.logged_in = False
                    logout()
                    st.rerun()

        confirm()

with st.expander("📋 Account Details:" , width=500 ,  expanded=False):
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
                st.session_state["new_email"] = st.text_input("New Email address:")

                if st.button("🗃️Submit"):
                    if st.session_state.new_email != "":
                        print("Updated new email",st.session_state.new_email)
                        st.session_state["email_toast"] = "Email is changed successfully 👍"
                        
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
                        conn.commit()

                        st.session_state.user_mail = st.session_state.new_email

                    if st.session_state.new_name != "":
                        print("Updated new name",st.session_state.new_name)
                        st.session_state["name_toast"] = "Name is changed successfully 👍"

                        cursor.execute(
                            "UPDATE Tasky_Users SET name=? where email=?",
                            (st.session_state.new_name, st.session_state.user_mail),
                        )
                        conn.commit()

                        st.session_state.user_name = st.session_state.new_name

                    st.session_state["edit_mode"] = False
                    
                    st.rerun()
                

""
""
"**This is how your Task Rating is calculated:**"
st.latex(r'''
         Task Rating=
        \left(\frac{Priority*60 + \frac{1}{Timeleft}*40}{100}\right)
    ''')       
for i in range(4):
    st.write("")
st.markdown(r"⚠️ Please note that Task Rating is a ombined outcome of priority and deadline set for the task , 60% dependent on  priority and 40% dependent on the deadline" )
       
# with st.expander("📋 Preferences:"):

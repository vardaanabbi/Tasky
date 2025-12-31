import streamlit as st
from database import database_connection


conn=database_connection()
cursor=conn.cursor()

# user_name = st.session_state.user_name
user_name="Utkarsh"
user_mail = st.session_state.user_mail
# user_mail="uttkarshthakur651@gmail.com"

user_table = user_mail.replace("@", "_").replace(".", "_")

# Settings
col1,col2,col3,col4= st.columns(4)

def logout():
    for k in list(st.session_state.keys()):
        del st.session_state[k]
    st.rerun()

with col1:
    st.markdown("## ⚙️ Settings")

with col4:
    if st.button("Delete my account"):
        @st.dialog("Confirm account deletion:")
        def confirm():
            st.warning("Are you sure to delete your account?")
            st.caption("*This action cannot be undone.")

            cancel, yes = st.columns(2)
            with cancel:
                if st.button("❌Cancel"):
                    st.rerun()

            with yes:
                if st.button("🗑️Yes, delete"):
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

                    logout()
                    st.warning("✅ Account deleted!")
                    st.rerun()

        confirm()

with st.expander("📋 Account Details:"):
    cola, colb = st.columns([0.8, 0.2])
    with cola:
        st.write("Current name:", user_name)
        st.write("Current email address:", user_mail)

    with colb:
        if st.button("Change"):
            with cola:
                new_name=st.text_input("New name:")
                new_email = st.text_input(
                    "New Email address:", key="new_email"
                )
                new_password = st.text_input(
                    "New Password:",
                    type="password",
                    key="new_password",
                )

                if st.button("🗃️Submit"):
                    if new_password!="":
                        confirm_password = st.text_input(
                        "Confirm Password:",
                        type="password",
                        key="new_password",
                        )
                        cursor.execute("UPDATE Tasky_Users SET password=?",(confirm_password,))
                        conn.commit()
                        st.toast("New password is updated",icon="👍")

                    if new_email!="":
                        new_user_table = user_mail.replace("@", "_").replace(".", "_")
                        cursor.execute("UPDATE Tasky_Users SET email=?",(new_email,))
                        cursor.execute(f"RENAME TABLE {user_table} TO {new_user_table}")
                        conn.commit()
                        st.toast("New email is updated",icon="👍")

                    if new_name!="":
                        cursor.execute("UPDATE Tasky_Users SET name=?",(new_name,))
                        conn.commit()
                        st.toast("New name is updated",icon="👍")
                    st.rerun()

# with st.expander("📋 Preferences:"):

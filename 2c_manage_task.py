import streamlit as st
from database import database_connection,sql
from datetime import date,datetime,timedelta,time
import time as tx

conn=database_connection()
cursor=conn.cursor()

if "delete_selected" not in st.session_state:
    st.session_state.delete_selected={}
if "multi_del" not in st.session_state:
    st.session_state.multi_del=False
if "flag0" not in st.session_state:
    st.session_state.flag0=False

PAGE_ID = "edit_tasks"

if st.session_state.last_page != PAGE_ID:
    st.session_state.multi_del = False
    st.session_state.flag0 = False
    st.session_state.delete_selected.clear()

    for key in list(st.session_state.keys()):
        if key.isdigit():
            st.session_state.pop(key)

    st.session_state.last_page = PAGE_ID

st.session_state.tasks_data={}

user_mail =st.session_state.user_mail
user_table = user_mail.replace("@", "_").replace(".", "_")


colx,coly,colz=st.columns([0.6,0.2,0.2])
with colx:
    st.markdown("## ✏️ Edit Tasks")

with colz:
    if st.button("Select multiple"):
        if not st.session_state.flag0:
            st.session_state.multi_del=True
            st.session_state.flag0=True
        else:
            st.session_state.multi_del=False
            st.session_state.flag0=False
            st.session_state.delete_selected={}
        st.rerun()     

cursor.execute(
    f"SELECT id, task, deadline, priority, reminder, custom_reminder FROM {user_table} WHERE task_status=0"
)
rows = cursor.fetchall()

if not rows:
    st.info("No task to edit.")
else:
    for tid, task, deadline, priority, reminder, custom_reminder in rows:
        col1,col2=st.columns([0.01,0.9])

        with col1:
            if st.session_state.multi_del:
                checked= st.checkbox("d",label_visibility="hidden",key=f"{tid}")

                if checked:
                    st.session_state.delete_selected[tid]=task
                else:
                    st.session_state.delete_selected.pop(tid,None)

        with col2:
            with st.expander(f"✏️ Edit: {task}"):
                new_task = st.text_input("Task", task, key=f"et_{tid}")
                new_deadline = st.date_input(
                    "Deadline", date.fromisoformat(deadline), key=f"ed_{tid}"
                )
                new_priority = st.slider(
                    "Priority", 1, 5, priority, key=f"ef_{tid}"
                )
                
                colm, coln = st.columns([0.2, 0.8])
                with colm:
                    new_reminder = st.checkbox(
                        "Email Reminder",
                        value=True if reminder == "ON" else False,
                        key=f"er_{tid}",
                    )

                if new_deadline >= date.today() + timedelta(days=2):
                    def_reminder = datetime.combine(new_deadline - timedelta(days=1), time(9, 0, 0))
                else:
                    def_reminder = datetime.now()

                with coln:
                    if new_reminder:
                        new_custom_remind =st.datetime_input(
                                label="⏱️Set reminder",
                                value=def_reminder,
                                min_value=date.today(),
                                max_value=datetime.combine(new_deadline, time(23, 59, 59)),
                                key=f"custom_remind_{tid}",
                                width=150,
                            )
                        new_custom_reminder=new_custom_remind.strftime("%Y-%m-%d %H:%M:%S"+f".{new_custom_remind.microsecond}")
                        
                    else:
                        new_custom_reminder = def_reminder

                cola, colb = st.columns(2)

                with cola:
                    if st.button("💾 Update Task", key=f"up_{tid}"):
                        try:
                            cursor.execute(
                                f"""
                                UPDATE {user_table}
                                SET task=?, deadline=?, priority=?, reminder=?, custom_reminder=?
                                WHERE id=?
                            """,
                                (
                                    new_task,
                                    str(new_deadline),
                                    new_priority,
                                    "ON" if new_reminder == True else "OFF",
                                    new_custom_reminder,
                                    tid,
                                ),
                            )

                            cursor.execute(
                                f"""
                                UPDATE reminders
                                SET task=?, deadline=?, priority=?, reminder=?, custom_reminder=?
                                WHERE email=? AND task=?
                            """,
                                (
                                    new_task,
                                    str(new_deadline),
                                    new_priority,
                                    "ON" if new_reminder == True else "OFF",
                                    new_custom_reminder,
                                    user_mail,
                                    task,
                                ),
                            )

                            conn.commit()

                            st.info("✅ Task updated!")
                            print(f"Updated Task:{task} ✏️")

                        except sql.IntegrityError as e:
                            st.error("❌ Duplicate task not allowed")

                with colb:
                    if st.button("🗑️ Delete Task", key=f"del_tid{task}"):
                        st.session_state.delete_selected.pop(tid,None)
                        st.session_state["delete_tid"] = tid
                        st.session_state["delete_task"] = task
                        st.session_state["show_confirm"] = True

with coly:
    if len(st.session_state.delete_selected)>0:
        if st.button("Delete"):
            for tid,task in st.session_state.delete_selected.items():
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
            st.toast("✅ Selected tasks were deleted successfully")
            tx.sleep(1)
            st.session_state.delete_selected.clear()
            st.session_state.multi_del = False
            st.session_state.flag0 = False
            st.rerun()
                
if st.session_state.get("show_confirm"):
    @st.dialog("Confirm deletion:")
    def confirm():
        tid = st.session_state["delete_tid"]
        task = st.session_state["delete_task"]
        st.info("Are you sure to delete this task?")
        st.caption("*This action cannot be undone.")

        cancel, yes = st.columns(2)
        with cancel:
            if st.button("❌Cancel"):
                st.session_state["show_confirm"] = False
                st.rerun()

        with yes:
            if st.button("🗑️Yes, delete"):
                st.session_state["show_confirm"] = False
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
                st.toast("✅ Task deleted!")
                tx.sleep(1)
                st.rerun()

    confirm()
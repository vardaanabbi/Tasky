import streamlit as st 
from database import database_connection
import time

def stream_instructions(text , delay : float = 0.02) :
    for lines in text :
        for words in lines.split():
            for letters in words:
                yield letters 
                time.sleep(delay)
            yield " "
            time.sleep(delay)

        yield "\n\n"
        time.sleep(delay)

if "stream" not in st.session_state :
    st.session_state.stream = True

if "verify" not in st.session_state :
    st.session_state.verify = False

if "regular" not in st.session_state :
    st.session_state.regular = False

if "clicked" not in st.session_state :
    st.session_state.clicked = True 

# user_name=st.session_state.user_name
user_mail =st.session_state.user_mail
# user_table = user_mail.replace("@", "_").replace(".", "_")

con = database_connection()
cursor = con.cursor()
cursor.execute(f"SELECT * FROM preferences WHERE email = ?" , (user_mail ,) )
preferences = cursor.fetchone()

if preferences[1:]==(None,None,None,None,None):
    st.session_state.regular=False


def new_user_page():
    st.set_page_config(page_title="Tasky Focus Mode " , page_icon="material/target:" , layout="wide" )
    st.title("TASKY :green[FOCUS] MODE :material/target:" ,width="stretch" , text_alignment= "center")
    st.caption("###  **This is Tasky's special focus mode designed to increase productivity** " , text_alignment="center" )

    for i in range(2):
        st.write(" ")

    st.space("small")
    st.markdown("### :rainbow[Here are some recommendations to increase your productivity in focus mode :material/keyboard_arrow_down: ] ")
    if st.session_state.stream == False :
        st.markdown("1. Turn on DND mode .\n 2. Sit alone in a peaceful atmosphere .\n 3. Keep aside all the sources of distraction .\n 4. Think of the purpose you are doing this for :material/trending_up:")
    text = [ "1. Turn on DND mode ." , 
             "2. Sit alone in a peaceful atmosphere ." ,
             "3. Keep aside all the sources of distraction ." ,
             "4. Think of the purpose you are doing this for :material/trending_up:"
            ]
    if st.session_state.stream :
        st.write_stream(stream_instructions(text))

    column1 , column2= st.columns([9,1],width="stretch")

    
    with column1 :
        
        st.space("small")
        if st.session_state.clicked:
            st.success("Disclosing a secret -> We have a special CP Mode for you inside Codeforces 🤫") 
            st.markdown(":blue-badge[Choose a platform :material/stat_minus_1:]")
            choices = []
            platforms = ["Hackerrank" , "Leetcode" , "Codechef" , "Codeforce :material/bolt:" , "Codewars"]
            
            for i in range(5):
                choice = st.checkbox(label=f" :yellow[**{platforms[i]}**]" , value= True if preferences[i+1]==1 else False , key= f"platform {i}")
                st.session_state.stream = False
                choices.append(choice)
                st.session_state.stream = False
            
            for i in range(5):
                if choices[i]==True:
                    choices[i]=1
                else:
                    choices[i]=0

            if st.button("Ready to Go :material/check_circle:" ,type="primary" , shortcut="Enter" , disabled=False) :
                cursor.execute(f"UPDATE preferences SET Hackerrank=?,Leetcode=?,Codechef=?,Codeforces=?,Codewars=? WHERE email=? " , (choices[0],choices[1],choices[2],choices[3],choices[4],user_mail))
                con.commit()
                st.toast("Preferences submitted successfully!! :material/recommend:")
                st.session_state.regular=True
                st.session_state.stream = True
                st.rerun()
                

def regular_page():
    st.set_page_config(page_title="Tasky Focus Mode " , page_icon=":material/target:" , layout="wide" )
    st.title("TASKY :green[FOCUS] MODE :material/target: " ,width="stretch" , text_alignment= "center")
    st.caption("###  **This is Tasky's special focus mode designed to increase productivity** " , text_alignment="center" )
 
    for i in range(2):
        st.write(" ")
    st.space("small")
    st.markdown("### :rainbow[Here are some recommendations to increase your productivity in focus mode :material/keyboard_arrow_down: ] ")
    if st.session_state.stream == False :
        st.markdown("1. Turn on DND mode .\n 2. Sit alone in a peaceful atmosphere .\n 3. Keep aside all the sources of distraction .\n 4. Think of the purpose you are doing this for :material/trending_up:")
    text = [ "1. Turn on DND mode ." , 
             "2. Sit alone in a peaceful atmosphere ." ,
             "3. Keep aside all the sources of distraction ." ,
             "4. Think of the purpose you are doing this for :material/trending_up:"
            ]
    if st.session_state.stream :
        st.write_stream(stream_instructions(text))
    column1 , column2= st.columns([7,3],width="stretch" , vertical_alignment="top")

    with column2:
        if st.button("Edit Preferences"):
            st.session_state.stream = True
            st.session_state.regular=False
            st.rerun()
        
    if st.session_state.clicked:
        platforms = ["Hackerrank" , "Leetcode" , "Codechef" , "Codeforces :material/bolt:" , "Codewars"]

        cursor.execute(f"SELECT * FROM preferences WHERE email = ?" , (user_mail ,) )
        preferences = cursor.fetchone() 

        platform = preferences.count(1)

        checked=[]
        for i in range(5):
            if preferences[i+1]==1:
                checked.append(platforms[i])
            
        if platform==1:
            columns,=st.columns(platform)
        else:
            columns=st.columns(platform)

        if platform == 1 :
            with columns :
                st.link_button(label=f":rainbow[{checked[0]}] " , url=f"https://www.{platforms[preferences.index(1)-1]}.com/" )

        elif platform == 2:
            with columns[0] :
                st.link_button(label=f":rainbow[{checked[0]}]" , url=f"https://www.{checked[0]}.com/" )
            with columns[1]:
                st.link_button(label=f":rainbow[{checked[1]}]" , url=f"https://www.{checked[1]}.com/" )
                
        elif platform == 3 :
            with columns[0] :
                st.link_button(label=f":rainbow[{checked[0]}]" , url=f"https://www.{checked[0]}.com/" )
            with columns[1]:
                st.link_button(label=f":rainbow[{checked[1]}]" , url=f"https://www.{checked[1]}.com/" )
            with columns[2]:
                st.link_button(label=f":rainbow[{checked[2]}]" , url=f"https://www.{checked[2]}.com/" )

        elif platform == 4 :
            with columns[0] :
                st.link_button(label=f":rainbow[{checked[0]}]" , url=f"https://www.{checked[0]}.com/" )
            with columns[1]:
                st.link_button(label=f":rainbow[{checked[1]}]" , url=f"https://www.{checked[1]}.com/" )
            with columns[2]:
                st.link_button(label=f":rainbow[{checked[2]}]" , url=f"https://www.{checked[2]}.com/" )
            with columns[3]:
                st.link_button(label=f":rainbow[{checked[3]}]" , url=f"https://www.{checked[3]}.com/" )


        elif platform == 5 :
            with columns[0] :
                st.link_button(label=f":rainbow[{checked[0]}]" , url=f"https://www.{checked[0]}.com/" )
            with columns[1]:
                st.link_button(label=f":rainbow[{checked[1]}]" , url=f"https://www.{checked[1]}.com/" )
            with columns[2]:
                st.link_button(label=f":rainbow[{checked[2]}]" , url=f"https://www.{checked[2]}.com/" )
            with columns[3]:
                st.link_button(label=f":rainbow[{checked[3]}]" , url=f"https://www.{checked[3]}.com/" )
            with columns[4]:
                st.link_button(label=f":rainbow[{checked[4]}]" , url=f"https://www.{checked[4]}.com/" )

                
        con.close()

if st.session_state.regular :
    regular_page()
    st.session_state.stream = False
else:
    new_user_page()

# .org for gfg baaki ke liye .com

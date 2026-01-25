import streamlit as st
from database import database_connection
import requests,time,random
import hashlib
from dotenv import load_dotenv
import os

load_dotenv()
apiKey=os.getenv("apiKey")
secret=os.getenv("secret")

if not apiKey:
    raise RuntimeError("apiKey is missing. Check your .env file.")

conn=database_connection()
cursor=conn.cursor()

user_mail = st.session_state.user_mail
user_table = user_mail.replace("@", "_").replace(".", "_")

cursor.execute(f"""SELECT codeforces_id , leetcode_id  FROM Tasky_Users WHERE email=?""",(user_mail,))
data=cursor.fetchall()

codeforces_id=data[0][0]
leetcode_id=data[0][1]

st.title("Practice :material/target:")

fields=["Competetive Programming","Mathematics"]
selection=st.segmented_control(label="Choose what to practice:",options=fields,selection_mode='single')

def register():
    cola,colb=st.columns([0.6,0.4])
    with cola:
        uname=st.text_input(label="Codeforces username:",key="id")
    with colb:
        st.markdown("")
        st.markdown("")
        if st.button("Sign-in"):
            try:
                # url=f"https://codeforces.com/api/user.info?handles={uname}"
                # user_details=requests.get(url).json()  
                # user=user_details['result'][0]
                cursor.execute(f"""UPDATE Tasky_Users SET codeforces_id=? WHERE email=? """,(uname,user_mail))
                conn.commit()
                return uname
            except:
                st.toast("Username not found!",duration=2)
        

# {'status': 'OK', 'result': [{'country': 'India', 'lastOnlineTimeSeconds': 1767246492, 'rating': 922, 'friendOfCount': 2, 'titlePhoto': 'https://userpic.codeforces.org/5203438/title/bb9c323da6efa9e7.jpg', 'handle': 'utquix_search', 'avatar': 'https://userpic.codeforces.org/5203438/avatar/180ff9ce64597f73.jpg', 'contribution': 0, 'organization': '', 'rank': 'newbie', 'maxRating': 922, 'registrationTimeSeconds': 1759507004, 'maxRank': 'newbie'}]}

if selection=="Competetive Programming":
    colx,coly=st.columns([0.25,0.75])

    with colx:
        platform=st.selectbox(label="Choose where to practice",options=["Leetcode","Codeforces  :material/bar_chart:"],index=None,placeholder="Select a platform",width=200)

    with coly:
        if platform=="Codeforces :material/bar_chart:":
            if not codeforces_id:
                codeforces_id=register()
                st.rerun()

        millis = int(time.time())
        rand="".join(random.choices("abcdefghijklmnopqrstuvwxyz1234567890",k=6))

        hashing=f"{rand}/user.friends?apiKey={apiKey}&onlyOnline=false&time={millis}#{secret}"

        hashed=hashlib.sha512(hashing.encode()).hexdigest()
        
        fr_url=f"https://codeforces.com/api/user.friends?apikey={apiKey}&onlyOnline=false&time={millis}&apiSig={rand}{hashed}"



        f"{fr_url}"
        frnds=requests.get(fr_url).json()
        f"{frnds}"


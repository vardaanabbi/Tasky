import streamlit as st 
import time
import requests 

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

def stream_data(data_variable):
    for letter in data_variable.split() :
        yield letter + " "
        time.sleep(0.03) 

tips = ("### :small[:violet-background[:blue[ **This is Tasky's special focus mode designed to increase productivity**]]]" )

st.set_page_config(page_title="Tasky Focus Mode " , page_icon="🎯" , layout="wide" )

st.title("TASKY :green[FOCUS] MODE 🎯" ,width="stretch" , text_alignment= "center")
#st.write_stream(stream_data(tips))
st.caption("### :green-background[:blue[ **This is Tasky's special focus mode designed to increase productivity** ]] " , text_alignment="center" )
# can use badges (highlight) , background text colour , logos , coloured text too for beautification 
for i in range(4):
    st.write(" ")

st.markdown(" :rainbow[Here are some recommendations to increase your productivity in focus mode .]\n 1. Turn on Airplane mode .\n 2. Sit alone in a peaceful atmosphere .\n 3. Keep away all the sources of distraction\n 4. Let's Focus :fire:")
st.markdown(":material/Settings: ")


column1 , column2= st.columns([9,1],width="stretch")
with column1 :
    if st.button("Ready to Go 🏹" ,type="primary" , shortcut="Enter" , disabled=False) :
        st.markdown(":blue-badge[Choose a platform ⬇️]")
        Hackerrank , Leetcode , Codewars , CodeChef , Codeforces = st.columns(5 ,width="stretch")
        with Hackerrank :
            st.link_button(label=":rainbow[Hackerrank]" , url="https://hackerrank.com/" )
        with Leetcode :
            st.link_button(label=":rainbow[Leetcode]" , url="https://leetcode.com/" )
        with Codewars :
            st.link_button(label=":rainbow[Codewars]" , url="https://codewars.com/" )
        with CodeChef:
            st.link_button(label=":rainbow[CodeChef]" , url="https://codechef.com/" )
        with Codeforces:
            st.link_button(label=":rainbow[Codeforces]" , url="https://codeforces.com/" )
        




#use st.navigation , st.switch page , st.pagelink in general as well as at cards in about us page . 
# check config.toml options in streamlit to apply a specific theme to the app

# you can read or study streamlit documentation for user authentication and functions like st.login , st.logout , st.user etc for
# the exact purpose what we require . read the documentation . 
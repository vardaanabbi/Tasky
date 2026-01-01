import streamlit as st

PAGE_ID = "roadmap"
if "last_page" not in st.session_state:
    st.session_state.last_page = None
if st.session_state.last_page != PAGE_ID:
    st.session_state.last_page = PAGE_ID



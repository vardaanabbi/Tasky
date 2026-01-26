import streamlit as st

st.set_page_config("About_Us" , layout="wide")
st.markdown("""
    <style>
.about-bg {
    background: linear-gradient(135deg, #EEF2FF, #F8FAFC);
    padding: 50px;
    border-radius: 24px;
}

.team-card {
    background-color: white;
    padding: 26px;
    border-radius: 18px;
    box-shadow: 0 10px 22px rgba(0,0,0,0.08);
    text-align: center;
    transition: transform 0.2s ease;
}
.team-card:hover {
    transform: translateY(-6px);
}

.name {
    font-size: 22px;
    font-weight: 800;
    margin-top: 12px;
}

.role {
    font-size: 14px;
    font-weight: 600;
    margin-bottom: 10px;
}

.desc {
    font-size: 14px;
    color: #334155;
    margin-bottom: 14px;
}

.links a {
    margin: 0 8px;
    text-decoration: none;
    font-weight: 700;
}

.links a:hover {
    text-decoration: underline;
}

/* Accent colors */
.frontend { color: #2563EB; }
.ai { color: #2563EB; }
.dashboard { color: #2563EB; }
</style>
""", unsafe_allow_html=True)

st.title(":material/handshake: Let Us Introduce Ourselves")
st.caption("The people behind Tasky — building productivity with passion")
st.markdown("---")

st.markdown('<div class="about-bg">', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="team-card">
        <div class="name frontend">Vardaan Abbi</div>
        <div class="role frontend">
             Authentication • PEC Mode • Focus Mode • AI Integration  
        </div>
        <div class="desc">
            • Developed the landing page and handled the authentication system with Email verification uding OTP , forgot password feature
            • Created PEC Mode featuring SGPA Calculation , personalized Time-Table , Mess-Menu display for the hostelers 
            • Built Focus Mode with coding Platform integration , managed session based navigation
            • Integrated AI - Powered roadmap feature for generating task_specific step by step plans .
            • handled the user experience and smooth flow of the web application , animation affects and time specific greetings  
        </div>
    <div class="links">
    <a href="https://github.com/vardaanabbi" target="_blank" class="frontend">GitHub</a> |
    <a href="https://www.linkedin.com/in/vardaan-abbi-95a564365" target="_blank" class="frontend">LinkedIn</a> |
    <br><br>
                <strong> Mail:</strong> vardaanabbi18@gmail.com
                </div>
    </div>
    """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
    <div class="team-card">
        <div class="name ai">Utkarsh Thakur</div>
        <div class="role ai">
            Dashboard • Task Management • Email Automation • Codeforces
        </div>
        <div class="desc">
            • Designed and built the post-login homepage with an intuitive dashboard 
            • Implemented CRUD operations on tasks along with progress tracking and visualization 
            • Automated Email reminders and notifications for tasks , allowing users to set custom reminders for due dates 
            • Sorted , prioritized, and categorized tasks : all , urgent , upcoming , pending and completed . 
            • Integrated Codeforces inside the web application ensuring better user experience , controlled the whole navigation part
    <div class="links">
    <a href="https://github.com/Utkarshthakur651" target="_blank" class="ai">GitHub</a> |
    <a href="https://www.linkedin.com/in/utkarsh-thakur-520b673a3" target="_blank" class="ai">LinkedIn</a> |
    <br><br>
                <strong> Mail:</strong> uttkarshthakur651@gmail.com
                </div>
    </div>
    """, unsafe_allow_html=True)


        
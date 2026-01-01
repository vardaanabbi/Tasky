import streamlit as st



st.set_page_config("About_Us" , layout="wide")
st.markdown("""
    <style>
        .about-bg {
            background: linear-gradient(135deg, #EEF2FF, #F8FAFC);
            padding: 50px;
            border-radius: 24px;
        }
        
        .team-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 24px;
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

st.title("🤝 Let Us Introduce Ourselves")
st.caption("The people behind Tasky — building productivity with passion")
st.markdown("---")

st.markdown("""
<div class="about-bg">
    <div class="team-grid">
        <div class="team-card">
            <div class="name frontend">Vardaan Abbi</div>
            <div class="role frontend">
                Welcome Page • Authentication •  UX Flow
            </div>
            <div class="desc">
                Designed the landing experience, login/signup popup,
                authentication system, and session-based navigation.
            </div>
            <div class="links">
                <a href="https://github.com/vardaanabbi" target="_blank" class="frontend">GitHub</a> |
                <a href="https://www.linkedin.com/in/vardaan-abbi-95a564365" target="_blank" class="frontend">LinkedIn</a> |
                <br><br>
                <strong> Mail:</strong> vardaanabbi18@gmail.com
            </div>
        </div>

        <div class="team-card">
            <div class="name ai">Utkarsh Kumar Thakur</div>
            <div class="role ai">
                AI Integration • Task Roadmaps • Email Automation
            </div>
            <div class="desc">
                Implemented AI-powered task roadmaps and automated
                email reminders to enhance task completion.
            </div>
            <div class="links">
                <a href="https://github.com/Utkarshthakur651" target="_blank" class="ai">GitHub</a> |
                <a href="https://www.linkedin.com/in/utkarsh-thakur-520b673a3" target="_blank" class="ai">LinkedIn</a> |
                <br><br>
                <strong> Mail:</strong> utkarshthakur651@gmail.com
            </div>
        </div>
                    
        <div class="team-card">
            <div class="name dashboard">Aadarsh Baloni</div>
            <div class="role dashboard">
                Dashboard • Task Management • Progress Tracking
            </div>
            <div class="desc">
                Built the dashboard experience including task creation,
                editing, updating, deletion, and progress visualization.
            </div>
            <div class="links">
                <a href="https://github.com/civilengineer2029" target="_blank" class="ai">GitHub</a> | 
                <a href="https://www.linkedin.com/in/aadarsh-baloni-a2a933374" target="_blank" class="dashboard">LinkedIn</a> |
                <br><br>
                <strong> Mail:</strong> aadarshbaloni.bt25civil@pec.edu.in
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)
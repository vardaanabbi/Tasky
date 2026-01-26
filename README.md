# 🚀 Tasky — Smart Task Management & Prioritization Platform

Tasky is a *user-specific task management and task prioritization web application* built as part of *Ideathon, organized by the **ACM Coding Club* at our college PEC Chandigarh .  
The platform focuses on *productivity, intelligent prioritization, focus enhancement, and student-centric utilities*, especially tailored for PEC students.

---

## 🧠 Problem Statement

Managing tasks efficiently while maintaining focus and meeting deadlines is a major challenge for students and developers. Existing tools often lack *smart prioritization, academic integration, and distraction control*.

*Tasky* solves this by combining:
- Intelligent task prioritization  
- Secure authentication  
- AI-assisted roadmaps  
- Focus-driven workflows  
- College-specific academic features  

---

## 🛠 Tech Stack

- *Backend & Logic:* Python  
- *Framework:* Streamlit  
- *Database:* SQLite3  
- *Frontend Styling:* CSS  
- *Email Services:* SMTP (Email verification & reminders)  
- *AI Integration:* Prompt-based AI Roadmap Generator ( Ollama ) 

---

## ✨ Key Features

### 🔐 Secure Authentication System
- User-specific accounts
- Email OTP verification during signup
- Secure login system
- Forgot password using email verification
- Email change with re-verification

---

### ✅ Task Management
- Add, edit, update, and delete tasks
- Task priority scale *(1–5)*
- Custom deadlines and reminders
- Manage tasks from a dedicated *My Tasks* section
- Delete individual tasks or entire task history

---

### 📊 Intelligent Task Prioritization
Tasks are scored using a *weighted algorithm*:
- *60% priority*
- *40% deadline*

Based on this, tasks are:
- Rated
- Sorted
- Categorized into:
  - Urgent (deadline within 1 day)
  - Upcoming
  - Pending
  - Completed
  - All tasks

---

### 📈 Progress Tracking
- Visual representation of completed vs total tasks
- Helps users monitor productivity trends

---

### ⏰ Email Reminders
- Custom date-based email reminders
- Automated reminder system
- Fully configurable from task settings

---

### 🤖 AI Roadmap Generator
- Select any task from *My Tasks*
- Provide contextual details
- Ollama AI generates a *step-by-step roadmap* tailored to the task
- Backend prompt engineering ensures relevant and structured outputs

---

### 🎯 Focus Mode
- Helps users stay distraction-free
- First-time setup allows selecting preferred coding platforms:
  - LeetCode
  - Codeforces
  - HackerRank
  - Codewars
  - Codechef
- Displays quick-access buttons based on preferences
- Preferences can be edited anytime
- *Special Feature:*  
  - Codeforces is embedded directly inside Tasky  
  - Users can solve problems *without leaving the platform*
- Includes focus instructions to maintain discipline

---

### 🎓 PEC Mode (Exclusive for PEC Students)
- One-time setup:
  - Hostel
  - Branch
  - Year
  - Semester
- Features include:
  - *SGPA Calculator*
  - *Day-specific class timetable* based on branch & semester
  - *Hostel-specific mess menu*
  - College academic calendar
- Personalized and dynamic content delivery

---

### 🎨 Enhanced User Experience
- Time-specific greetings with username
- Smooth animations
- Clean and intuitive UI flow
- Dashboard-oriented design

---

## 👥 Team Members & Contributions

### 👨‍💻 Vardaan Abbi
*Role:* Team Lead & Full-Stack Developer  

*Contributions:*
- Landing page
- Complete authentication system
- Email OTP verification
- Forgot password functionality
- Entire *PEC Mode*
- *Focus Mode* 
- SGPA calculation feature
- AI integration & roadmap logic
- Overall application flow & architecture
- Time-based greetings
- UI animations & UX improvements
- Day-specific timetable rendering

---

### 👨‍💻 Utkarsh Thakur
*Role:* Full-Stack Developer  

*Contributions:*
- Post-authentication home page
- Roadmap UI design 
- Complete *Codeforces integration*
- Task progress visualization
- Email reminder automation
- Settings section
- Streamlit widget handling
- Task sorting logic
- Dashboard experience:
  - Task creation
  - Editing
  - Updating
  - Deletion

---

## 📌 Event Details

- *Event:* Ideathon  
- *Organized By:* ACM Coding Club  
- *Project Type:* Web Application  

---

## 📬 Contact & Links

Contributor details, GitHub profiles, LinkedIn profiles, and email addresses are available inside the *About Section* of the application.

---

## 🤝 Teamwork & Collaboration

While individual responsibilities were clearly defined, the project was completed through:
- Continuous collaboration
- Regular idea discussions
- Code reviews and integration
- Shared problem-solving mindset

Together, we successfully delivered a **real-world problem-solving solution** in the form of a web application.

Looking to achieve more ahead !

---

## Installation

### Clone the repository:
    git clone <repository_url>
    cd Team-Code-Blooded-

--- 

### Create and activate a virtual environment:
    python -m venv venv     
    venv\Scripts\activate        # Windows
    source venv/bin/activate     # Linux/Mac

---

### Install dependencies:
    pip install -r requirements.txt
    Install Ollama from the browser and run model "gpt-oss:120b-cloud"

---

### Run the application:
    streamlit run app.py         #In terminal 1         
    python run Email_reminder.py #In terminal 2

---

## Usage
    Open the app in your browser.
    Use the sidebar to add, update, or delete tasks.
    Tasks will automatically sort based on priority and deadline.
    Receive email reminders for upcoming tasks.
    Includes AI-generated task roadmaps.
    PEC mode specially designed for PEC students 
    Focus mode for Practicing on various coding platforms
    Special Codeforces inbuilt for practicing without leaving the platform . 
    Calculate SGPA in PEC mode . 

---

## ⭐ Final Note

Tasky is built with a strong emphasis on *productivity, security, intelligence, and student needs*.  
It is not just a task manager—it is a *complete productivity ecosystem*.

If you find this project useful, feel free to ⭐ the repository!
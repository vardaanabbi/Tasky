# Tasky - Your Task Manager

A web-based Task Manager application that helps you add, manage, and organize tasks efficiently. Designed to improve productivity, it supports task tracking with deadlines, priorities, and automated reminders.

## Features

    💠Add Tasks             : Quickly create tasks with titles, descriptions, priority levels, and deadlines.
    💠Update & Delete Tasks : Edit task details or remove completed/obsolete tasks.
    💠Task Sorting          : Automatically sorts tasks based on priority and deadlines for better task management.
    💠Email Reminders       : Sends email notifications to remind users about upcoming or overdue tasks.
    💠Future AI Integration : Work is in progress to integrate AI capabilities to generate roadmaps and intelligent suggestions for completing tasks efficiently.

## Technology Stack
    💠 Frontend             : Streamlit (Python)
    💠 Backend              : SQLite (for task database)
    💠 Email Notifications  : SMTP
    💠 Python Packages      : pandas, datetime, smtplib, etc.

## Installation

### Clone the repository:
    git clone <repository_url>
    cd Team-Code-Blooded-

### Create and activate a virtual environment:
    python -m venv venv     
    venv\Scripts\activate        # Windows
    source venv/bin/activate     # Linux/Mac

### Install dependencies:
    pip install -r requirements.txt

### Run the application:
    streamlit run app.py         #In terminal 1         
    python run Email_reminder.py #In terminal 2

## Usage
    Open the app in your browser.
    Use the sidebar to add, update, or delete tasks.
    Tasks will automatically sort based on priority and deadline.
    Receive email reminders for upcoming tasks.
    Future updates will include AI-generated task roadmaps.

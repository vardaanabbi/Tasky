import streamlit as st
from database import database_connection 
import time
import datetime 
from PIL import Image

user_name = st.session_state.user_name
user_mail = st.session_state.user_mail

if "sgpa_calculator_page" not in st.session_state :
    st.session_state.sgpa_calculator_page = False

if "sgpa_calculator" not in st.session_state:
    st.session_state.sgpa_calculator = False

if "submitted" not in st.session_state:
    st.session_state.submitted = False

if "submit" not in st.session_state :
    st.session_state.submit = False

if "check_academics" not in st.session_state :
    st.session_state.check_academics = True

if "regular_user" not in st.session_state :
    st.session_state.regular_user = False

if "new_user" not in st.session_state :
    st.session_state.new_user = False

if "sgpa" not in st.session_state :
    st.session_state.sgpa = None


def check_sgpa():
    con  = database_connection()
    cursor = con.cursor()
    cursor.execute(f"SELECT sgpa FROM Tasky_Users WHERE email = ?" , (user_mail,))
    sgpa = cursor.fetchone()
    con.close()
    return sgpa 


sgpa = check_sgpa()

def semester(year):
    if year==None:
        return 0
    elif year == 1:
        sem = st.radio(label=":red-badge[choose your semester :]" ,options=["Semester 1" , "Semester 2"] ,index=None , key= "year1" )
        if sem=="Semester 1":
            return 1
        elif sem=="Semester 2":
            return 2
        
    elif year == 2:
        sem = st.radio(label=":red-badge[choose your semester :]" ,options=["Semester 3" , "Semester 4"] , index=None ,key="year2")
        if sem=="Semester 3":
            return 3
        elif sem=="Semester 4":
            return 4
    elif year == 3:
        sem = st.radio(label=":red-badge[choose your semester :]" ,options=["Semester 5"] , index=None , key="year3")
        if sem=="Semester 5":
            return 5


subjects={
1: {
    "CSE" : [("Maths",4) , ("Discipline",1) , ("Communication",3) , ("Physics",4) , ("IEEE",4) , ("EVS",1) , ("CP",4) , ("Orientation",1) ] ,
    "CIVIL" :[("Maths",4) , ("Discipline",1) , ("Communication",3) , ("SOM",4) , ("Physics",4) , ("EVS",1) , ("CP",4) , ("Orientation",1) ] ,
    "AI" : [("Maths",4) , ("Chemistry",4) , ("ED",4) , ("Human Values",1) , ("Mechatronics",4) , ("Skill Workshop",2) , ("Discipline",1) , ("Product Design",2) , ("Orientation",1)] ,
    "DS" : [("Maths",4) , ("Discipline",1) , ("Communication",3) , ("Physics",4) , ("IEEE",4) , ("EVS",1) , ("CP",4) , ("Orientation",1) ] ,        
    "AERO" : [("Maths",4) , ("Chemistry",4) , ("ED",4) , ("Human Values",1) , ("Product Design",2) , ("Mechatronics",4) , ("Skill Workshop" , 2) , ("Discipline",1) , ("Orientation",1)] ,
    "ECE" : [("Maths",4) , ("Chemistry",4) , ("ED",4) , ("Human Values",1) , ("Product Design",2) , ("Mechatronics",4) , ("Skill Workshop" , 2) , ("Discipline",1) , ("Orientation",1) ] ,
    "VLSI" : [("Maths",4) , ("Chemistry",4) , ("ED",4) , ("Human Values",1) , ("Product Design",2) , ("Mechatronics",4) , ("Skill Workshop" , 2) , ("Discipline",1)  , ("Orientation",1)] ,
    "EE" : [("Maths",4) , ("Discipline",1) , ("Communication",3) , ("Physics",4) , ("IEEE",4) , ("EVS",1) , ("CP",4) , ("Orientation",1) ] ,
    "MECHANICAL" : [("Maths",4) , ("Chemistry",4) , ("ED",4) , ("Human Values",1) , ("Product Design",2) , ("Mechatronics",4) , ("Skill Workshop" , 2) , ("Discipline",1) , ("Orientation",1)] ,
    "METTA" : [("Maths",4) , ("Chemistry",4) , ("ED",4) , ("Human Values",1) , ("Product Design",2) , ("Mechatronics",4) , ("skill workshop" , 2) , ("Discipline",1) , ("Orientation",1) ] ,
    "PROD" : [("Maths",4) , ("Discipline",1) , ("Communication",3) , ("SOM",4) , ("Physics",4) , ("EVS",1) , ("CP",4) , ("Orientation",1)] ,
    "MnC" : [("Maths",4) , ("Chemistry",4) , ("ED",4) , ("Human Values",1) , ("Mechatronics",4) , ("Skill Workshop" , 2) , ("Discipline",1) , ("Product Design",2) , ("Orientation",1)] 
    },

2 : {
    "CSE" : [("Chemistry",4) , ("ED",4) , ("Maths",4) , ("Mechatronics",4) , ("Skill Workshop",2) , ("Human Values",1) , ("Product Design",2)] ,
    "CIVIL" : [("Maths",4) , ("Chemistry",4) , ("ED",4) , ("Human Values",1) , ("Product Design",2) , ("Mechatronics",4) , ("skill workshop" , 2)] ,
    "AI" : [("Maths",4) , ("Communication",3) , ("Physics",4) , ("IEEE",4) , ("EVS",1) , ("CP",4) ] ,       
    "DS" : [("Chemistry",4) , ("ED",4) , ("Maths",4) , ("Mechatronics",4) , ("Skill Workshop",2) , ("Human Values",1) , ("Product Design",2)] ,           
    "AERO" : [("Maths",4) , ("Communication",3) , ("SOM",4) , ("Physics",4) , ("EVS",1) , ("CP",4)] ,
    "ECE" : [("Maths",4) , ("Communication",3) , ("Physics",4) , ("IEEE",4) , ("EVS",1) , ("CP",4)] ,
    "VLSI" : [("Maths",4) , ("Communication",3) , ("Physics",4) , ("IEEE",4) , ("EVS",1) , ("CP",4)] ,
    "EE" : [("Chemistry",4) , ("ED",4) , ("Maths",4) , ("Mechatronics",4) , ("Skill Workshop",2) , ("Human Values",1)] ,
    "MECHANICAL" : [("Maths",4) , ("Communication",3) , ("SOM",4) , ("Physics",4) , ("EVS",1) , ("CP",4)] ,
    "METTA" : [("Maths",4) , ("Communication",3) , ("SOM",4) , ("Physics",4) , ("EVS",1) , ("CP",4)] ,
    "PROD" : [("Maths",4) , ("Chemistry",4) , ("ED",4) , ("Human Values",1) , ("Product Design",2) , ("Mechatronics",4) , ("Skill Workshop",2)] ,
    "MnC" :  [("Maths",4) , ("Communication",3) , ("Physics",4) , ("IEEE",4) , ("EVS",1) , ("CP",4) ]
                },

3 : {
    "CSE" : [("HSM",3) , ("Data Structures",4) , ("Data Science and ML",4) , ("OOP's",4) , ("Discrete Structures",4)] ,
    "CIVIL" : [("Geo Informatics",4) , ("Fluid Mech",4) , ("Structural Analysis",4) , ("Transportation",4) , ("Building Material and Construction",4)] ,             
    "AI" : [("HSM",3) , ("Data Structures",4) , ("Data Science and ML",4) , ("OOP's",4) , ("Mathematical AI",4)] ,        
    "DS" : [("HSM",3) , ("Data Structures",4) , ("OS",4) , ("CN",4) , ("Python for DS",4)] ,
    "AERO" : [("Aerodynamics",4) , ("Aero Performance",4) , ("Aero Material",4) , ("Aero System",4) , ("Fundamentals",4) , ("HSM",3)] ,
    "ECE" : [("Digital Logic",4) , ("Devices and Circuits",4) , ("Citrcuit Theory",4) , ("Probability",4) , ("HSM",3) , ("MOOC",3)] ,
    "VLSI" : [("Digital Logic",4) , ("Network and Circuit Theory",4) , ("Semi Material",4) , ("Semi Circuits",4) , ("HSM",3) , ("MOOC",3) ] ,
    "EE" : [("Network and System",4) , ("Electrical Machine",4) , ("Power System",4) , ("Measurement and Instrumentation",4) , ("HSM",3) ] ,
    "MECHANICAL" : [("Thermodynamics",4) , ("MoM",3) , ("KoM",3) , ("Fluid Mech",3) , ("Physical Mettalurgy",3) , ("Manufacturing",4)] ,
    "METTA" : [("Special Materials",4) , ("Mettalurgy",4) , ("Electric Vehicle Material",4) , ("Thermo and Kinetics",4) , ("Metta of Non Ferrous metals",4) , ("Physical Metta",4)] ,
    "PROD" : [("Kinematics and Dynamics",4) , ("Casting Mettalurgy",4) , ("Engineering Economy",4) , ("Machine Science",4) , ("Manufaturing and Metrology",4)] ,
    "MnC" : [("OOP's",4) , ("Discrete Mathematics",4) ,("Data Structures",4) , ("Groups and Rings", 4) , ("Real Analysis" , 4) , ("MOOC" , 3)]
               },

4: {
    "CSE" : [("OS",4) , ("CN",4) , ("IOT",4) , ("AI",4) , ("Design and Analysis of Algo",4) , ("Arhcitecture and Organisation",4)] ,
    "CIVIL" : [("Concrete structure",4) , ("Structural Analysis",3) , ("Soil Mechanics",4) , ("Irrigation and Hydraulics",4) , ("Environment",4) , ("Railway,Airport and Tunnel",3) , ("EVC",3)] ,          
    "AI" : [("OS",4) , ("Software Engineering",4) , ("AI",4) , ("Modern Database",4) , ("Data Exploartion",4)] ,
    "DS" : [("Discrete Structures",4) , ("AI",4) , ("DBMS",4) , ("Data Sci and ML",4) , ("Data Analytics",4) , ("Statistical Thinking",4)] ,
    "AERO" : [("High Speed Aerodynamic",4) , ("Aero Structures",4) , ("Gas Turbine Propulsion",4) , ("Fluid Dynamics",4) , ("Stability and Control",4) , ("HSM",3)] ,
    "ECE" : [("Analog",4) , ("Analog and Digital",4) , ("Signal and System",4) , ("Control System",4) , ("Vlsi",4) , ("Microprocessor and Microcontroller",4)] ,
    "VLSI" : [("Analog",4)  , ("Signal and System",4) , ("Semi Memories",4) , ("Microfabrication",4) , ("Digital Vlsi",4) , ("Microprocessor and Microcontroller",4)] ,
    "EE" : [("Control System",4) , ("Electrical Machine",4) , ("Power System",4) , ("Power Electronics",4) , ("Analog and Digital",4) , ("Renewable Technologies",4)] ,
    "MECHANICAL" : [("HSM",3) , ("Manufacturing",4) , ("Thermodynamics",4) , ("Refrigerators and AC",4) , ("Vibrations",4) , ("Dynamics of Machines",4)] ,
    "METTA" : [("HSM",3), ("Iron Tech",4) , ("Corrosion and Control",4) , ("Metal Casting Tech",4) , ("Behaviour of Materials",4) , ("Heat treatment and Phase Tranformation",4)] ,
    "PROD" : [("HSM",3) , ("Machine and Tool Design",4) , ("Industrial Enginnering",4) , ("Supply Chain",4) , ("Production and Operation",4) , ("Joining and Forming",4)] ,
    "MnC" : [("Diferrential Equations " ,4 ), ("Probability and Stats", 4) , ("Numerical Analysis" , 4) , ("OS and Processor Architecture" , 4) , ("Design and Analysis of Algorithms" , 4) , ("EVC Course" , 3)]               },

5 : {
    "CSE" : [("Soft computing",4) , ("DBMS",4) , ("Software Engineering",4) , ("Minor_Project",4) , ("Theory of Computation",4) ] ,
    "CIVIL" : [("Design of Steel Structure",4) , ("Concrete Structures",4) , ("Environment",3) , ("Foundation",4) , ("Hydrology and Hydraulic",4) , ("Minor Project",4)] ,          
    "AI" : [("Deep Learning",4) , ("Theory of Computation",4) , ("CN",4) , ("Minor Project",4) , ("Human Machine Interaction",4) ] ,         
    "DS" : [("Software Engineering",4) , ("IOT",4) , ("Minor Project",4) , ("Anaytical Tools",4) , ("Data Acquisition",4)] ,
    "AERO" : [("Vehicle Design",4) , ("Aerospace Propulsion",4) , ("Flight Control",4) , ("Structural Analysis",4) , ("Minor Project",4)] ,
    "ECE" : [("Computer Architecture",4) , ("Mobile Communication",4) , ("Digital Signal",4) , ("Microwave and Radar",4) , ("Minor Project",4)] ,
    "VLSI" : [("Embedded Systems Design",4) , ("Analog IC Design",4) , ("Electronic Packaging",4) , ("Vlsi Testing",4) , ("Minor Project",4)] ,
    "EE" : [("Electric Vehicles",4) , ("Electric Drives",4) , ("Minor Project",4) , ("Microprocessor and Microcontroller",4) , ("Power system Protection",4)] ,
    "MECHANICAL" : [("Design of Mech systems",3), ("Heat and Mass transfer",4) , ("CAD/CAM",3) , ("Production and Operation Management",3) , ("Minor Project",4) , ("Measurement and Control",4) ] ,
    "METTA" : [("Steel Tech",4) , ("Welding Tech",4) , ("Material Testing",4) , ("Minor Project",4) , ("Adv Material Processing",4)] ,           
    "PROD" : [("Smart Manufacturing",4) , ("Design of Machine",4) , ("Quality Control",4) , ("Operations Research",4) , ("Minor Project",4)] ,          
    "MnC" : [("Number Theory and Cryptography" , 4) , ("AI" , 4) , ("DBMS" ,4) , ("Theory of Computation", 4) , ("Minor Project" , 4)] 
               }
}

TIMETABLE = {
"CSE" : [("Monday" , r"c:\Users\kumar\Downloads\cse_monday.jpeg" ) , ("Tuesday" , r"c:\Users\kumar\Downloads\cse_tuesday.jpeg " ) , ("Wednesday" , r"c:\Users\kumar\Downloads\cse_wed.jpeg ") , ("Thursday" , r" c:\Users\kumar\Downloads\cse_thursday.jpeg") ,("Friday" , r"c:\Users\kumar\Downloads\cse_friday.jpeg ") ] , 
"AI" : [("Monday" , r"c:\Users\kumar\Downloads\ai_mon.jpeg " ) , ("Tuesday" , r"c:\Users\kumar\Downloads\ai_tue.jpeg" ) , ("Wednesday" , r"c:\Users\kumar\Downloads\ai_wed.jpeg ") , ("Thursday" , r"c:\Users\kumar\Downloads\ai_thursday.jpeg ") ,("Friday" , r" c:\Users\kumar\Downloads\ai_friday.jpeg") ] ,
"CIVIL" : [("Monday" , r"c:\Users\kumar\Downloads\civil_mon.jpeg " ) , ("Tuesday" , r" c:\Users\kumar\Downloads\civil_tues.jpeg" ) , ("Wednesday" , r"c:\Users\kumar\Downloads\civil_wed.jpeg ") , ("Thursday" , r"c:\Users\kumar\Downloads\civil_thurs.jpeg ") ,("Friday" , r"c:\Users\kumar\Downloads\civil_fri.jpeg ") ] ,
"AERO" : [("Monday" , r"c:\Users\kumar\Downloads\aero_mon.jpeg " ) , ("Tuesday" , r" c:\Users\kumar\Downloads\aero_tues.jpeg" ) , ("Wednesday" , r" c:\Users\kumar\Downloads\aero_wed.jpeg") , ("Thursday" , r"c:\Users\kumar\Downloads\aero_thurs.jpeg ") ,("Friday" , r"c:\Users\kumar\Downloads\aero_fri.jpeg ") ] ,
"DS" : [("Monday" , r"c:\Users\kumar\Downloads\ds_mon.jpeg " ) , ("Tuesday" , r"c:\Users\kumar\Downloads\ds_tues.jpeg" ) , ("Wednesday" , r"c:\Users\kumar\Downloads\ds_wed.jpeg") , ("Thursday" , r"c:\Users\kumar\Downloads\ds_thurs.jpeg ") ,("Friday" , r"c:\Users\kumar\Downloads\ds_fri.jpeg ") ] ,                   
"MECHANICAL" : [("Monday" , r"c:\Users\kumar\Downloads\mech_mon.jpeg " ) , ("Tuesday" , r"c:\Users\kumar\Downloads\mech_tues.jpeg " ) , ("Wednesday" , r"c:\Users\kumar\Downloads\mech_wed.jpeg ") , ("Thursday" , r"c:\Users\kumar\Downloads\mech_thurs.jpeg ") ,("Friday" , r"c:\Users\kumar\Downloads\mech_fri.jpeg ") ] ,          
"EE" : [("Monday" , r"c:\Users\kumar\Downloads\ee_mon.jpeg " ) , ("Tuesday" , r"c:\Users\kumar\Downloads\ee_tues.jpeg " ) , ("Wednesday" , r"c:\Users\kumar\Downloads\ee_wed.jpeg ") , ("Thursday" , r"c:\Users\kumar\Downloads\ee_thurs.jpeg ") ,("Friday" , r"c:\Users\kumar\Downloads\ee_fri.jpeg ") ] ,           
"ECE" : [("Monday" , r"c:\Users\kumar\Downloads\ece_mon.jpeg " ) , ("Tuesday" , r" c:\Users\kumar\Downloads\ece_tues.jpeg" ) , ("Wednesday" , r"c:\Users\kumar\Downloads\ece_wed.jpeg ") , ("Thursday" , r" c:\Users\kumar\Downloads\ece_thurs.jpeg") ,("Friday" , r"c:\Users\kumar\Downloads\ece_fri.jpeg") ] ,           
"VLSI" : [("Monday" , r" c:\Users\kumar\Downloads\vlsi_mon.jpeg" ) , ("Tuesday" , r"c:\Users\kumar\Downloads\vlsi_tues.jpeg " ) , ("Wednesday" , r"c:\Users\kumar\Downloads\vlsi_wed.jpeg ") , ("Thursday" , r"c:\Users\kumar\Downloads\vlsi_thurs.jpeg ") ,("Friday" , r"c:\Users\kumar\Downloads\vlsi_fri.jpeg ") ] ,           
"METTA" : [("Monday" , r"c:\Users\kumar\Downloads\mech_mon.jpeg " ) , ("Tuesday" , r"c:\Users\kumar\Downloads\mech_tues.jpeg " ) , ("Wednesday" , r"c:\Users\kumar\Downloads\mech_wed.jpeg ") , ("Thursday" , r"c:\Users\kumar\Downloads\mech_thurs.jpeg ") ,("Friday" , r"c:\Users\kumar\Downloads\mech_fri.jpeg ") ] ,           
"PROD" : [("Monday" , r"c:\Users\kumar\Downloads\prod_mon.jpeg " ) , ("Tuesday" , r"c:\Users\kumar\Downloads\prod_tues.jpeg " ) , ("Wednesday" , r"c:\Users\kumar\Downloads\prod_wed.jpeg ") , ("Thursday" , r"c:\Users\kumar\Downloads\prod_thurs.jpeg ") ,("Friday" , r"c:\Users\kumar\Downloads\prod_fri.jpeg ") ] ,           
"MnC" : [("Monday" , r"c:\Users\kumar\Downloads\mnc_mon.jpeg " ) , ("Tuesday" , r"c:\Users\kumar\Downloads\mnc_tues.jpeg " ) , ("Wednesday" , r"c:\Users\kumar\Downloads\mnc_wed.jpeg ") , ("Thursday" , r"c:\Users\kumar\Downloads\mnc_thurs.jpeg ") ,("Friday" , r"c:\Users\kumar\Downloads\mnc_fri.jpeg ") ] ,
            
            }

def convert_grades(grade):
    if grade.upper() == "A+" :
        grade = 10
        return grade
    elif grade.upper() == "A":
        grade = 9
        return grade
    elif grade.upper() == "B+":
        grade = 8
        return grade
    elif grade.upper() == "B" :
        grade = 7
        return grade
    elif grade.upper() == "C+":
        grade = 6
        return grade
    elif grade.upper() == "C" :
        grade = 5 
        return grade
    elif grade.upper() == "D":
        grade = 4
        return grade
    elif grade.upper() == "F":
        grade = 0
        return grade
    elif grade.upper() == "":
        pass
    else :
        if st.session_state.submitted:
            st.error("Please Enter a valid Grade !")
        return None

# sort out hsm or analog and digital in EE sem 3 and sem 4 .

def sgpa_calculator():
    con = database_connection()
    cursor = con.cursor()
    cursor.execute(f"SELECT branch , year , sem FROM Tasky_Users WHERE email = ?" , (user_mail,))
    details = cursor.fetchone()
    con.close()
    branch , year , sem = details[0] , details[1] , details[2]

    selected_semester = sem

    global Grades
    Grades = {}

    global subjects 
    if selected_semester:
        for courses in subjects[selected_semester].keys() :
            if branch == courses:
                global scores
                scores = []
                for subject in  subjects[selected_semester][courses] :
                    grade =st.text_input(label= f"Enter your Grade in {subject[0]}" , help="Enter the grade in alphabets : A+ , B , d+ ..." , width="stretch" , key= f"s1 {branch} {subject}")
                    converted_grade = convert_grades(grade)
                    scores.append(subject[1])
                    Grades[subject[0]] = converted_grade        
                  
                if st.button(label = "SUBMIT" , type="primary"):
                    st.session_state.submitted =True
                    
                    if st.session_state.submitted :
                        
                        print(Grades.values())
                        if None not in Grades.values():
                            try :
                                sgpa = 0
                                total_credits = 0  
                                for grades , credits in zip(Grades.values() , scores):
                                    total_credits += credits
                                    sgpa += grades*credits
                                st.success(f"Wonderful ! You Scored {sgpa/total_credits:.2f} SGPA 🤓") 
                                final_sgpa = f"{sgpa/total_credits:.2f}"
                                insert_sgpa(final_sgpa)
                                time.sleep(1.5)
                            
                                st.session_state.submitted=False
                                st.session_state.sgpa_calculator = False
                                st.rerun()

                            except ZeroDivisionError :
                                st.error("Please Enter the Grades")
                        else:
                            st.error("Please Enter a valid Grade !")

def insert_sgpa(final_sgpa):
    con = database_connection()
    cursor = con.cursor()
    cursor.execute(f"UPDATE Tasky_Users SET sgpa = ? WHERE email = ?"  , (final_sgpa,user_mail))
    con.commit()
    con.close()

def academic_details_page():
    
    st.title("Tasky PEC Mode :material/school: ")
    st.caption("Tasky's special PEC Mode designed for managing college shedule :material/sentiment_calm: :material/school: .")

    for gap in range(4):
        st.write("    ")
    st.header("**Academic Details :**")
    st.toast("Fill in The Correct Details!" , duration = 3)
    branch = st.selectbox(label="**Select your Course** 🎓 :" , options = ["CSE" , "AI" , "DS" ,"MnC" , "ECE" , "EE" , "VLSI" , "MECHANICAL" ,"AERO" , "CIVIL" , "METTA" , "PRODUCTION"] ,index=None)
    year = st.selectbox(label="**Choose year:**",options=[1,2,3],index=None,placeholder="Select-a-year")
    selected_semester = semester(year)
    hostel = st.selectbox("Choose your Hostel:" , options=["Shivalik" , "Kalpana Chawla" , "Kurukshetra" , "Himalaya" , "Day Scholar"] , index = None)
    if st.button("Submit Details") :
        if branch and year and selected_semester and hostel :
            st.toast("Details submitted Succesfully !")
            st.session_state.submit = True
            if st.session_state.submit :
                insert_academics(branch , year , selected_semester , hostel)
                st.session_state.check_academics = True
                st.rerun()
        else :
            st.error("Please Select the Options To Proceed")

def check_academics() :
    con = database_connection()
    cursor = con.cursor()
    cursor.execute("SELECT branch , year , sem , hostel FROM Tasky_Users WHERE email = ?" , (user_mail,))
    details = cursor.fetchone()
    con.commit()
    con.close()
    return details

today = datetime.date.today()
today = today.strftime("%A")
tomorrow = datetime.date.today() + datetime.timedelta(days=1)
tomorrow = tomorrow.strftime("%A")

def time_table(data) :

    if today == "Saturday" or today == "Sunday" :
        img = Image.open(r"c:\Users\kumar\Downloads\meme.jpeg" )
        img_res = img.resize((1000,700) , Image.LANCZOS)
        st.image(img_res , caption="bas kr bawle aaj bhi class attend krega kya ?" )
    else :

        for branch in TIMETABLE.keys() :
            if branch == data[0] :
                for day in TIMETABLE[branch] :
                    if day[0] == today :
                        img = Image.open(day[1])
                        img_res = img.resize((1000,700) , Image.LANCZOS)

                        st.image(img_res , caption=f"{day[0]} Time-Table :material/arrow_warm_up: " )
                    else :
                        pass


def tomorrow_time_table(data):
    if tomorrow == "Saturday" or tomorrow == "Sunday" :
        img = Image.open(r"c:\Users\kumar\Downloads\meme.jpeg" )
        img_res = img.resize((1000,700) , Image.LANCZOS)
        st.image(img_res , caption="bas kr bawle kal bhi class attend krega kya ?" )
    else :
        for branch in TIMETABLE.keys() :
            if branch == data[0] :
                for day in TIMETABLE[branch] :
                    if day[0] == tomorrow :
                        img = Image.open(day[1])
                        img_res = img.resize((1000,700) , Image.LANCZOS)

                        st.image(img_res , caption=f"{day[0]} Time-Table :material/arrow_warm_up: " )


data = check_academics()

def regular_academic_page():          
    
    st.title("Tasky PEC Mode :material/school: ")
    st.caption("Tasky's special PEC Mode designed for managing college shedule :material/sentiment_calm: :material/school:.")
    
    for gap in range(2):
        st.write("    ")

    col1,edit_academic_details = st.columns([7,3])

    with edit_academic_details :
        if st.button("Change Academic Details" ):
            st.session_state.check_academics = False
            st.session_state.new_user = True
            st.session_state.regular_user = False
            st.session_state.sgpa = None
            
            st.rerun()


    if st.session_state.sgpa != None :
        switch = st.toggle("Show Sgpa" , value=False)
        if switch :
            st.success(f"Your current sgpa is {st.session_state.sgpa} 🤓" , width= 240)

    else :
        if st.session_state.sgpa_calculator_page :
            st.markdown("## :red-badge[**Curious about sgpa ? Click on the button below :material/keyboard_arrow_down: to calculate your sgpa**]")
            if st.button(label="Calculate SGPA" , type="primary"):
                st.session_state.sgpa_calculator = True
            
            if st.session_state.sgpa_calculator :
                    sgpa_calculator()  
    
    time_table(data)

    column1 , column2 = st.columns([6,4] , width="stretch")
    with column1 :
        switch3 = st.toggle("Tomorrow's Class Shedule" , value=False)
        if switch3:
            tomorrow_time_table(data)
    
    if data[3] != "Day Scholar" :

        if data[3] == "Shivalik" :
            if st.toggle("Mess-Menu" , False ):
                st.warning("will be added soon !")
                # st.image(r"mess menu 1" , width = 600)

        elif data[3] == "Kalpana Chawla" :
            if st.toggle("Mess-Menu" , False ):
                st.error("No data available at the moment ")

        else :
            if st.toggle("Mess-Menu" , False ):
                st.error("No data available at the moment ")

    else :
        pass

    with column2 :
        switch1 = st.toggle("Check Academic calender :material/calendar_today:" , value=False) 
        if switch1 :
            st.image(r"c:\Users\kumar\Downloads\academic calender updated.jpeg" , width = 600)


def insert_academics(branch , year , sem , hostel):
    con = database_connection()
    cursor = con.cursor()
    cursor.execute(f'''
    UPDATE Tasky_Users SET branch = ? , year = ? , sem = ? , hostel = ?  WHERE email = ? ''', (branch ,year , sem , hostel , user_mail))
    con.commit()
    con.close()
    st.session_state.regular_user = True
    st.session_state.new_user = False
    st.session_state.submit = False
    

 
if st.session_state.check_academics :
    row = check_academics()
    if row :
        branch ,year,sem , hostel  = row 
        if branch and year and sem and hostel:
            st.session_state.regular_user = True
            st.session_state.new_user = False
        else :
            st.session_state.new_user = True
            st.session_state.regular_user = False


if sgpa[0] != None :
    st.session_state.sgpa = sgpa[0]
    st.session_state.sgpa_calculator_page = False
else :
    st.session_state.sgpa_calculator_page = True

if st.session_state.new_user :
    academic_details_page()

elif st.session_state.regular_user :
    # st.session_state.check_academics = False
    regular_academic_page()
    st.write("state:" , dict(st.session_state) )

















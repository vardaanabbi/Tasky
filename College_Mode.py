import streamlit as st

if "sgpa_calculator_page" not in st.session_state :
    st.session_state.sgpa_calculator_page = True

if "sgpa_calculator" not in st.session_state:
    st.session_state.sgpa_calculator = False

def semester(year):
    if year == 1:
        sem = st.radio(label=":red-badge[choose your semester :]" ,options=["Semester 1" , "Semester 2"] ,index=None , key= "year1" )
        return sem
    elif year == 2:
        sem = st.radio(label=":red-badge[choose your semester :]" ,options=["Semester 3" , "Semester 4"] , index=None ,key="year2")
        return sem
    elif year == 3:
        sem = st.radio(label=":red-badge[choose your semester :]" ,options=["Semester 5" , "Semester 6"] , index=None , key="year3")
        return sem
    elif year == 4:
        sem = st.radio(label=":red-badge[choose your semester :]" ,options=["Semester 7" , "Semester 8"] , index=None , key="year4")
        return sem
    else :
        # st.error("Please select year of education")
        pass
    
subjects_S1 = {
    "CSE" : ["Maths" , "Discipline" , "Communication" , "Physics" , "IEEE" , "EVS" , "CP" , "Orientation" ] ,
    "CIVIL" :["Maths" , "Discipline" , "Communication" , "SOM" , "Physics" , "EVS" , "CP" , "Orientation" ] ,
    "AI" : ["Maths" , "Chemistry" , "ED" , "Human Values" , "Mechatronics" , "Siemen Workshop" , "Discipline" , "Product Design" , "Orientation"] ,
    "DS" : ["Maths" , "Discipline" , "Communication" , "Physics" , "IEEE" , "EVS" , "CP" , "Orientation" ] ,        
    "AERO" : ["Maths" , "Chemistry" , "ED" , "Human Values" , "Product Design" , "Mechatronics" , "Skill Workshop" , "Discipline" , "Orientation"] ,
    "ECE" : ["Maths" , "Chemistry" , "ED" , "Human Values" , "Product Design" , "Mechatronics" , "Skill Workshop" , "Discipline" , "Orientation" ] ,
    "VLSI" : ["Maths" , "Chemistry" , "ED" , "Human Values" , "Product Design" , "Mechatronics" , "Skill Workshop" , "Discipline"  , "Orientation"] ,
    "EE" : ["Maths" , "Discipline" , "Communication" , "Physics" , "IEEE" , "EVS" , "CP" , "Orientation" ] ,
    "MECHANICAL" : ["Maths" , "Chemistry" , "ED" , "Human Values" , "Product Design" , "Mechatronics" , "Skill Workshop" , "Discipline" , "Orientation"] ,
    "METTA" : ["Maths" , "Chemistry" , "ED" , "Human Values" , "Product Design" , "Mechatronics" , "Skill Workshop" , "Discipline" , "Orientation" ] ,
    "PROD" : ["Maths" , "Discipline" , "Communication" , "SOM" , "Physics" , "EVS" , "CP" , "Orientation"] ,
    "MnC" : ["Maths" , "Chemistry" , "ED" , "Human Values" , "Mechatronics" , "Siemen Workshop" , "Discipline" , "Product Design" , "Orientation"] 
               }

subjects_S2 = {
    "CSE" : ["Chemistry" , "ED" , "Maths" , "Mechatronics" , "Siemen Workshop" , "Human Values"] ,
    "CIVIL" : ["Maths" , "Chemistry" , "ED" , "Human Values" , "Product Design" , "Mechatronics" , "Skill Workshop"] ,
    "AI" : ["Maths" , "Communication" , "Physics" , "IEEE" , "EVS" , "CP" ] ,       
    "DS" : ["Chemistry" , "ED" , "Maths" , "Mechatronics" , "Siemen Workshop" , "Human Values"] ,           
    "AERO" : ["Maths" , "Communication" , "SOM" , "Physics" , "EVS" , "CP"] ,
    "ECE" : ["Maths" , "Communication" , "Physics" , "IEEE" , "EVS" , "CP"] ,
    "VLSI" : ["Maths" , "Communication" , "Physics" , "IEEE" , "EVS" , "CP"] ,
    "EE" : ["Chemistry" , "ED" , "Maths" , "Mechatronics" , "Siemen Workshop" , "Human Values"] ,
    "MECHANICAL" : ["Maths" , "Communication" , "SOM" , "Physics" , "EVS" , "CP"] ,
    "METTA" : ["Maths" , "Communication" , "SOM" , "Physics" , "EVS" , "CP"] ,
    "PROD" : ["Maths" , "Chemistry" , "ED" , "Human Values" , "Product Design" , "Mechatronics" , "Siemen Workshop"] ,
    "MnC" :  ["Maths" , "Communication" , "Physics" , "IEEE" , "EVS" , "CP" ]
                }

subjects_S3 = {
    "CSE" : ["HSM" , "Data Structures" , "Data Science and ML" , "OOP's" , "Discrete Structures"] ,
    "CIVIL" : ["Geo Informatics" , "Fluid Mech" , "Structural Analysis" , "Transportation" , "Building Material and Construction"] ,             
    "AI" : ["HSM" , "Data Structures" , "Data Science and ML" , "OOP's" , "Mathematical AI"] ,        
    "DS" : ["HSM" , "Data Structures" , "OS" , "CN" , "Python for DS"] ,
    "AERO" : ["Aerodynamics" , "Aero Performance" , "Aero Material" , "Aero System" , "Fundamentals" , "HSM"] ,
    "ECE" : ["Digital Logic" , "Devices and Circuits" , "Citrcuit Theory" , "Probability" , "HSM" , "MOOC"] ,
    "VLSI" : ["Digital Logic" , "Network and Circuit Theory" , "Semi Material" , "Semi Circuits" , "HSM" , "MOOC" ] ,
    "EE" : ["Network and System" , "Electrical Machine" , "Power System" , "Measurement and Instrumentation" , "HSM" ] ,
    "MECHANICAL" : ["Thermodynamics" , "MoM" , "KoM" , "Fluid Mech" , "Physical Mettalurgy" , "Manufacturing"] ,
    "METTA" : ["Special Materials" , "Mettalurgy" , "Electric Vehicle Material" , "Thermo and Kinetics" , "Metta of Non Ferrous metals" , "Physical Metta"] ,
    "PROD" : ["Kinematics and Dynamics" , "Casting Mettalurgy" , "Engineering Economy" , "Machine Science" , "Manufaturing and Metrology"] ,
    "MnC" : []
               }

subjects_S4 = {
    "CSE" : ["OS" , "CN" , "IOT" , "AI" , "Design and Analysis of Algo" , "Arhcitecture and Organisation"] ,
    "CIVIL" : ["Concrete structure" , "Structural Analysis" , "Soil Mechanics" , "Irrigation and Hydraulics" , "Environment" , "Railway,Airport and Tunnel" , "EVC"] ,          
    "AI" : ["OS" , "Software Engineering" , "AI" , "Modern Database" , "Data Exploartion"] ,
    "DS" : ["Discrete Structures" , "AI" , "DBMS" , "Data Sci and ML" , "Data Analytics" , "Statistical Thinking"] ,
    "AERO" : ["High Speed Aerodynamic" , "Aero Structures" , "Gas Turbine Propulsion" , "Fluid Dynamics" , "Stability and Control" , "HSM"] ,
    "ECE" : ["Analog" , "Analog and Digital" , "Signal and System" , "Control System" , "Vlsi" , "Microprocessor and Microcontroller"] ,
    "VLSI" : ["Analog"  , "Signal and System" , "Semi Memories" , "Microfabrication" , "Digital Vlsi" , "Microprocessor and Microcontroller"] ,
    "EE" : ["Control System" , "Electrical Machine" , "Power System" , "Power Electronics" , "Analog and Digital" , "Renewable Technologies"] ,
    "MECHANICAL" : ["HSM" , "Manufacturing" , "Thermodynamics" , "Refrigerators and AC" , "Vibrations" , "Dynamics of Machines"] ,
    "METTA" : ["HSM", "Iron Tech" , "Corrosion and Control" , "Metal Casting Tech" , "Behaviour of Materials" , "Heat treatment and Phase Tranformation"] ,
    "PROD" : ["HSM" , "Machine and Tool Design" , "Industrial Enginnering" , "Supply Chain" , "Production and Operation" , "Joining and Forming"] ,
    "MnC" : []
               }

subjects_S5 = {
    "CSE" : ["Soft computing" , "DBMS" , "Software Engineering" , "Minor_Project" , "Theory of Computation" ] ,
    "CIVIL" : ["Design of Steel Structure" , "Concrete Structures" , "Environment" , "Foundation" , "Hydrology and Hydraulic" , "Minor Project"] ,          
    "AI" : ["Deep Learning" , "Theory of Computation" , "CN" , "Minor Project" , "Human Machine Interaction" ] ,         
    "DS" : ["Software Engineering" , "IOT" , "Minor Project" , "Anaytical Tools" , "Data Acquisition"] ,
    "AERO" : ["Vehicle Design" , "Aerospace Propulsion" , "Flght Control" , "Structural Analysis" , "Minor Project"] ,
    "ECE" : ["Computer Architecture" , "Mobile Communication" , "Digital Signal" , "Microwave and Radar" , "Minor Project"] ,
    "VLSI" : ["Embedded Systems Design" , "Analog IC Design" , "Electronic Packaging" , "Vlsi Testing" , "Minor Project"] ,
    "EE" : ["Electric Vehicles" , "Electric Drives" , "Minor Project" , "Microprocessor and Microcontroller" , "Power system Protection"] ,
    "MECHANICAL" : ["Design of Mech systems" , "Heat and Mass transfer" , "CAD/CAM" , "Production and Operation Management" , "Minor Project" , "Measurement and Control" ] ,
    "METTA" : ["Steel Tech" , "Welding Tech" , "Material Testing" , "Minor Project" , "Adv Material Processing"] ,           
    "PROD" : ["Smart Manufacturing" , "Design of Machine" , "Quality Control" , "Operations Research" , "Minor Project"] ,          
    "MnC" : []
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
    elif grade.upper() == "" :
        pass
    else :
        st.error("Please Enter a valid Grade !")

credits_s1 = {
    "Maths" : 4 , "Physics" : 4 , "IEEE" : 4 , "CP" : 4 , "SOM" : 4 , "Chemistry" : 4 , "ED" : 4 ,  "Mechatronics" : 4 ,             
    "Communication" : 3 ,
    "Product Design" : 2  , "Siemen Workshop" : 4 , "Skill Workshop" : 2 ,
    "Orientation" : 1 , "EVS" : 1 , "Discipline" : 1 , "Human Values" : 1          
            }

credits_s3 = {
    "HSM" : 3 , "Data Structures" : 4 , "Data Science and ML" : 4 , "OOP's" : 4 , "Discrete Structures" : 4 ,         
    "Geo Informatics" : 4 , "Fluid Mech" : 4 , "Structural Analysis" : 4 , "Transportation" : 4 , "Building Material and Construction" : 4 ,
    "Mathematical AI" : 4 , "OS" : 4, "CN" : 4 , "Python for DS" : 4 , "Aerodynamics" : 4 , "Aero Performance" : 4 , "Aero Material" : 4 , "Aero System" : 4 , "Fundamentals" : 4 ,
    "Digital Logic" : 4 , "Devices and Circuits" : 4 , "Citrcuit Theory" : 4 , "Probability" : 4 , "HSM" : 3 , "MOOC" : 3 ,                   
    "Network and Circuit Theory" : 4 , "Semi Material" : 4 , "Semi Circuits" : 4 , "Network and System" : 4 , "Electrical Machine" : 4 ,        
    "Power System" : 4 , "Measurement and Instrumentation" : 4 , "Analog and Digital" : 4 ,           
    "Thermodynamics" : 4 , "MoM" : 3 , "KoM" : 3 , "Fluid Mech" : 3 , "Physical Mettalurgy" : 3 , "Manufacturing" : 4 ,         
    "Special Materials" : 4 , "Mettalurgy" : 4 , "Electric Vehicle Material" : 4 , "Thermo and Kinetics" : 4 , "Metta of Non Ferrous metals" : 4 , "Physical Metta" : 4 ,         
    "Kinematics and Dynamics" : 4 , "Casting Mettalurgy" : 4 , "Engineering Economy" : 4 , "Machine Science" : 4 , "Manufaturing and Metrology" : 4        
              }

credits_s4 = { 
    "OS" : 4 , "CN" : 4 , "IOT" : 4 , "AI" : 4 , "Design and Analysis of Algo" : 4 , "Arhcitecture and Organisation" : 4 ,
    "Concrete structure" : 4 , "Structural Analysis" : 3 , "Soil Mechanics" : 4 , "Irrigation and Hydraulics" : 4 , "Environment" : 4 , "Railway,Airport and Tunnel" : 3 , "EVC" : 3 ,            
    "Software Engineering" : 4 , "Modern Database" : 4 , "Data Exploartion" : 4 ,  "Discrete Structures" : 4 , "DBMS" : 4 , "Data Sci and ML" : 4 , "Data Analytics" : 4 , "Statistical Thinking" : 4 ,       
    "High Speed Aerodynamic" : 4 , "Aero Structures" : 4 , "Gas Turbine Propulsion" : 4 , "Fluid Dynamics" : 4 , "Stability and Control" : 4 , "HSM" : 3,       
    "Analog" : 4 , "Analog and Digital" : 4 , "Signal and System" : 4 , "Control System" : 4 , "Vlsi" : 4 , "Microprocessor and Microcontroller" : 4 ,        
    "Semi Memories" : 4 , "Microfabrication" : 4 , "Digital Vlsi" : 4 , "Electrical Machine" : 4 , "Power System" : 4 , "Power Electronics" : 4 , "HSM" : 3 , "Renewable Technologies" : 4 ,         
    "Manufacturing" : 4  , "Thermodynamics" : 4 , "Refrigerators and AC" : 4 , "Vibrations" : 4 , "Dynamics of Machines" : 4 ,         
    "Iron Tech" : 4 , "Corrosion and Control" : 4 , "Metal Casting Tech" : 4 , "Behaviour of Materials" : 4 , "Heat treatment and Phase Tranformation" : 4 ,          
    "Machine and Tool Design" : 4 , "Industrial Enginnering" : 4 , "Supply Chain" : 4 , "Production and Operation" : 4 , "Joining and Forming" : 4         
}

credits_s5 = {
    "Soft computing" : 4 , "DBMS" : 4 , "Software Engineering" : 4 , "Theory of Computation" : 4 ,           
    "Design of Steel Structure" : 3 , "Concrete Structures" : 3 , "Environment" : 4 , "Foundation" : 3 , "Hydrology and Hydraulic" : 3 , "Minor Project" : 4 ,          
    "Deep Learning" : 4 , "CN" : 4 , "Deep Learning" : 4 , "Human Machine Interaction" : 4 , "IOT" : 4 , "Anaytical Tools" : 4 , "Data Acquisition" : 4 ,      
    "Vehicle Design" : 4 , "Aerospace Propulsion" : 4 , "Flght Control" : 4 , "Structural Analysis" : 4 ,  "Computer Architecture" : 4 , "Mobile Communication" : 4 ,
    "Digital Signal" : 4 , "Microwave and Radar" : 4 , "Embedded Systems Design" : 4 , "Analog IC Design" : 4 , "Electronic Packaging" : 4 , "Vlsi Testing" : 4 ,          
    "Electric Vehicles" : 4 , "Electric Drives" : 4 , "Microprocessor and Microcontroller" : 4 , "Power system Protection" : 4 ,               
    "Design of Mech systems" : 3 , "Heat and Mass transfer" : 4 , "CAD/CAM" : 3 , "Production and Operation Management" : 3 , "Measurement and Control" : 4 ,         
    "Steel Tech" : 4 , "Welding Tech" : 4 , "Material Testing" : 4 , "Adv Material Processing" : 4 , "Smart Manufacturing" : 4 , "Design of Machine" : 4 , "Quality Control" : 4 , "Operations Research" : 4                
        }

#sem1  

# settle siemen workshop and skill workshop issue in semester subjects . 


# subjects_s6 = {'''
#     "CSE" : ["Intern 1" , "Intern 2" , "Intern 3"]   
#     "CIVIL" : ["Intern 1" , "Intern 2" , "Intern 3"]  
#     "AI" : ["Intern 1" , "Intern 2" , "Intern 3"]           
#     "DS" : ["Intern 1" , "Intern 2" , "Intern 3"]
#     "MnC" : ["Intern 1" , "Intern 2" , "Intern 3"]
#     "ECE" : ["Intern 1" , "Intern 2" , "Intern 3"]
#     "VLSI" : ["Intern 1" , "Intern 2" , "Intern 3"]
#     "EE" : ["Intern 1" , "Intern 2" , "Intern 3"]
#     "MECH" : ["Intern 1" , "Intern 2" , "Intern 3"]
#     "AERO" : ["Intern 1" , "Intern 2" , "Intern 3"]   
#     "METTA" : ["Intern 1" , "Intern 2" , "Intern 3"]
#     "PROD" : ["Intern 1" , "Intern 2" , "Intern 3"]
            # '''}

# sort out the subjects thing in skill and siemen workshop 
# sort out hsm or analog and digital in EE sem 3 and sem 4 .

def sgpa_calculator():
    branch = st.selectbox(label="**Select your Course** 🎓 :" , options = ["CSE" , "AI" , "DS" ,"MnC" , "ECE" , "EE" , "VLSI" , "MECHANICAL" ,"AERO" , "CIVIL" , "METTA" , "PRODUCTION"] ,index=None)
    year = st.slider(label="**Select year of education**" , min_value=0 , max_value=4 , step=1 )

    selected_semester = semester(year)

    Grades = {}

    for courses in subjects_S1.keys() :
        if branch == courses and selected_semester == "Semester 1" :
            scores = []
            for subjects in  subjects_S1[courses] :
                grade =st.text_input(label= f"Enter your Grade in {subjects}" , help="Enter the grade in alphabets : A+ , B , D+ ..." , width="stretch" , key= f"s1 {branch} {subjects}")
                converted_grade = convert_grades(grade)
                scores.append(credits_s1[subjects])
                if converted_grade is not None :
                    Grades[subjects] = converted_grade        
            sgpa = 0
            total_credits = 0    
            if st.button(label = "SUBMIT" , type="primary"):
                try :
                    for grades , credits in zip(Grades.values() , scores):
                        total_credits += credits
                        sgpa += grades*credits
                    st.success(f"Wonderful ! You Scored {sgpa/total_credits:.2f} SGPA 🤓") 
                except ZeroDivisionError :
                    st.error("Please Enter the Grades")

                    

    #sem 2: 

    for courses in subjects_S2.keys() :
        if branch == courses and selected_semester == "Semester 2" :
            scores = []
            for subjects in  subjects_S2[courses] :
                grade = st.text_input(label= f"Enter your Grade in {subjects}" , help="Enter the grade in alphabets : A+ , B , D+ ..." , width="stretch" , key=f"s2 {branch} {subjects}")
                converted_grade = convert_grades(grade)
                scores.append(credits_s1[subjects])
                if converted_grade is not None :
                    Grades[subjects] = converted_grade  
            sgpa = 0
            total_credits = 0 
            if st.button(label = "SUBMIT" , type="primary"):
                try :       
                    for grades , credits in zip(Grades.values() , scores):
                        total_credits += credits
                        sgpa += grades*credits 
                    st.success(f"Wonderful ! You Scored {sgpa/total_credits:.2f} SGPA 🤓")
                except ZeroDivisionError :
                    st.error("Please Enter the Grades")
                    

    #sem3 :

    for courses in subjects_S3.keys() :
        if branch == courses and selected_semester == "Semester 3" :
            scores = []
            for subjects in  subjects_S3[courses] :
                grade = st.text_input(label= f"Enter your Grade in {subjects}" , help="Enter the grade in alphabets : A+ , B , D+ ..." , width="stretch" , key= f"s3 {branch} {subjects}")
                converted_grade = convert_grades(grade)
                scores.append(credits_s3[subjects])
                if converted_grade is not None :
                    Grades[subjects] = converted_grade
                    sgpa = 0
            total_credits = 0 
            if st.button(label = "SUBMIT" , type="primary"):
                try :       
                    for grades , credits in zip(Grades.values() , scores):
                        total_credits += credits
                        sgpa += grades*credits 
                    st.success(f"Wonderful ! You Scored {sgpa/total_credits:.2f} SGPA 🤓")
                except ZeroDivisionError:
                    st.error("Please Enter all Grades")

    #sem 4

    for courses in subjects_S4.keys() :
        if branch == courses and selected_semester == "Semester 4" :
            scores = []
            for subjects in  subjects_S4[courses] :
                grade = st.text_input(label= f"Enter your Grade in {subjects}" , help="Enter the grade in alphabets : A+ , B , D+ ..." , width="stretch" , key= f"s4 {branch} {subjects}")
                converted_grade = convert_grades(grade)
                scores.append(credits_s4[subjects])
                if converted_grade is not None :
                    Grades[subjects] = converted_grade
                    sgpa = 0
            total_credits = 0 
            if st.button(label = "SUBMIT" , type="primary"):
                try :       
                    for grades , credits in zip(Grades.values() , scores):
                        total_credits += credits
                        sgpa += grades*credits 
                    st.success(f"Wonderful ! You Scored {sgpa/total_credits:.2f} SGPA 🤓")
                except ZeroDivisionError :
                    st.error("Please Enter the Grades")
                    

    #sem 5

    for courses in subjects_S5.keys() :
        if branch == courses and selected_semester == "Semester 5" :
            scores = []
            for subjects in  subjects_S5[courses] :
                grade = st.text_input(label= f"Enter your Grade in {subjects}" , help="Enter the grade in alphabets : A+ , c , b+ " , width="stretch" , key=f"s5 {branch} {subjects}")
                converted_grade = convert_grades(grade)
                scores.append(credits_s5[subjects])
                if converted_grade is not None :
                    Grades[subjects] = converted_grade
            sgpa = 0
            total_credits = 0 
            if st.button(label = "SUBMIT" , type="primary"):
                try :       
                    for grades , credits in zip(Grades.values() , scores):
                        total_credits += credits
                        sgpa += grades*credits 
                    st.success(f"Wonderful ! You Scored {sgpa/total_credits:.2f} SGPA 🤓")
                except ZeroDivisionError :
                    st.error("Please Enter the Grades")
                    

def sgpa_calculator_page():
    
    st.title("Tasky Academics Mode 🎓")
    st.caption("Tasky's special Academics Mode designed for managing college academics 🥸🎓.")

    for gap in range(4):
        st.write("    ")
    st.markdown("## :red-badge[**Curious about sgpa ? Click on the button below to calculate your sgpa**]")
    if st.button(label="Caculate SGPA" , type="primary"):
        st.session_state.sgpa_calculator = True

if st.session_state.sgpa_calculator_page :
    sgpa_calculator_page()

if st.session_state.sgpa_calculator :
    sgpa_calculator()

# Starting the Google Classroom thing : 
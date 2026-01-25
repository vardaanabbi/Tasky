import sqlite3 as sql 
import hashlib as hash 

def database_connection():
    return sql.connect("database.db" , check_same_thread=False)

def Create_Users():
    connection = database_connection()
    cursor = connection.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Tasky_Users (
        id INTEGER PRIMARY KEY AUTOINCREMENT  ,
        name TEXT NOT NULL, 
        email TEXT UNIQUE NOT NULL, 
        password TEXT NOT NULL,
        preferences TEXT , 
        year INTEGER , 
        branch TEXT  ,
        sem INTEGER ,
        sgpa REAL ,
        hostel TEXT 
    ) 
    ''')

    cursor.execute(''' 
    CREATE TABLE IF NOT EXISTS reminders(
        email TEXT,
        task TEXT, 
        deadline TEXT,
        priority INTEGER,
        task_status INTEGER DEFAULT 0,
        reminder TEXT,
        custom_reminder TEXT,
        reminded INTEGER DEFAULT 0
    ) 
    ''')

    cursor.execute(''' 
    CREATE TABLE IF NOT EXISTS preferences(
        email TEXT,
        Hackerrank INTEGER,
        Leetcode INTEGER,
        Codechef INTEGER,
        Codeforces INTEGER,
        geeksforgeeks INTEGER
    ) 
    ''')


    connection.commit()
    connection.close()


def hash_pass(password):
    #.encode() converts it bytes , sha256() hash it into 256 bit format and hexdigest() converts it into hexa readable form for database
    return hash.sha256(password.encode()).hexdigest()

def signup(name , email , password):
    connection = database_connection()
    cursor = connection.cursor()

    try:
        cursor.execute('''
        INSERT INTO Tasky_Users (name , email , password) VALUES (? , ? , ?)''' 
        , (name , email.strip() , password) )
        cursor.execute('''
        INSERT INTO preferences (email) VALUES (? )''' 
        , (email.strip() ,) )
        connection.commit()
        return True
    except sql.IntegrityError:
        return False
    finally:
        connection.close()
                       
def login(email , password):
    connection = database_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM Tasky_Users WHERE email = ? AND password = ?",(email.strip() , password))                    
    user = cursor.fetchone()
    connection.close()
    return user 

def reset_pass(email , new_pass):
    hash_new_pass = hash_pass(new_pass)
    connection = database_connection()
    cursor = connection.cursor()
    cursor.execute(" UPDATE Tasky_Users SET password = ? WHERE email = ? ", (hash_new_pass , email))
    connection.commit()
    updated = cursor.rowcount > 0 
    connection.close()
    return updated 
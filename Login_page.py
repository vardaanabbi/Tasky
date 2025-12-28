from database import database_connection, sql
import hashlib as hash 

def hash_pass(password):
    return hash.sha256(password.encode()).hexdigest()

def signup(name , email , password):
    print(f"signup: '{email}','{email.strip()}'")
    connection = database_connection()
    cursor = connection.cursor()
    try:
        cursor.execute('''
        INSERT INTO Tasky_Users (name , email , password) VALUES (? , ? , ?)''' 
        , (name , email.strip() , hash_pass(password)) )
        connection.commit()
        return True
    except sql.IntegrityError:
        return False
    finally :
        connection.close()
                       
def login(email , password):
    print(f"login: '{email}','{email.strip()}'")
    connection = database_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM Tasky_Users WHERE email = ? AND password = ?",(email.strip() , hash_pass(password)))                    
    user = cursor.fetchone()
    connection.close()
    return user 
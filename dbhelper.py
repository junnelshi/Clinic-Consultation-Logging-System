import sqlite3 
import os 
from datetime import datetime
from werkzeug.security import generate_password_hash

def connect():
    base_path = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(base_path, 'clinic.db')
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    return connection 

def init_database():
    conn = connect()
    cur = conn.cursor()

    cur.execute('''
        CREATE TABLE IF NOT EXISTS Doctor (
                docID INTEGER PRIMARY KEY AUTOINCREMENT,
                docFName TEXT NOT NULL,
                docLName TEXT NOT NULL,
                docAddress TEXT NOT NULL,
                docSpecial TEXT NOT NULL 
        )
    ''')

    cur.execute('''
        CREATE TABLE IF NOT EXISTS Patient (
                patID INTEGER PRIMARY KEY AUTOINCREMENT,
                patFName TEXT NOT NULL,
                patLName TEXT NOT NULL,
                patBDate DATE NOT NULL,
                patTelNo TEXT NOT NULL 
        )
    ''')

    cur.execute('''
        CREATE TABLE IF NOT EXISTS Consultation (
                consultID INTEGER PRIMARY KEY AUTOINCREMENT,
                patID INTEGER NOT NULL,
                docID INTEGER NOT NULL,
                consultDate DATETIME NULL,
                diagnosis TEXT NOT NULL,
                prescription TEXT NOT NULL,
                FOREIGN KEY (patID) REFERENCES Patient(patID),
                FOREIGN KEY (docID) REFERENCES Doctor(docID)
        )
    ''')

    cur.execute('''
        CREATE TABLE IF NOT EXISTS Users (
                userID INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL, 
                firstname TEXT NOT NULL, 
                lastname TEXT NOT NULL, 
                email TEXT NOT NULL UNIQUE
        )
    ''')

    cur.execute("SELECT * FROM Users Where username='admin'")
    if cur.fetchone() is None:
        cur.execute('''
            INSERT INTO Users (username, password, firstname, lastname, email)
            VALUES(?, ?, ? ,?, ?)
        ''', ('admin', generate_password_hash('admin'), 'Local', 'Admin', 'admin@example.com'))
    
    conn.commit()
    conn.close()

def getall(table):
    conn = connect()
    cur = conn.cursor()
    cur.execute(f"SELECT * FROM {table}")
    rows = cur.fetchall()
    conn.close()
    return rows

# function doctor 

def add_doctor(docFName, docLName, docAddress, docSpecial): 
    conn = connect()
    cur = conn.cursor()
    cur.execute('''
            INSERT INTO Doctor (docFName, docLName, docAddress, docSpecial)
            VALUES(?, ?, ? ,?)
        ''', (docFName, docLName, docAddress, docSpecial))
    conn.commit()
    conn.close()

def get_all_doctors(): 
    return getall('Doctor')

def get_doctor(docID):
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM Doctor WHERE docID=?", (docID,))
    row = cur.fetchone()
    conn.close()
    return row

def update_doctor(docID, docFName, docLName, docAddress, docSpecial): 
    conn = connect()
    cur = conn.cursor()
    cur.execute('''
            UPDATE Doctor 
            SET docFName=?, docLName=?, docAddress=?, docSpecial=?
            WHERE docID=?
        ''', (docFName, docLName, docAddress, docSpecial, docID))
    conn.commit()
    conn.close()

def delete_doctor(docID): 
    conn = connect()
    cur = conn.cursor()
    cur.execute("DELETE FROM Doctor WHERE docID=?", (docID,))
    conn.commit()
    conn.close()

# function patient

def add_patient(patFName, patLName, patBDate, patTelNo): 
    conn = connect()
    cur = conn.cursor()
    cur.execute('''
            INSERT INTO Patient (patFName, patLName, patBDate, patTelNo)
            VALUES(?, ?, ? ,?)
        ''', (patFName, patLName, patBDate, patTelNo))
    conn.commit()
    conn.close()

def get_all_patients(): 
    return getall('Patient')

def get_patient(patID):
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM Patient WHERE patID=?", (patID,))
    row = cur.fetchone()
    conn.close()
    return row 

def update_patient(patID, patFName, patLName, patBDate, patTelNo): 
    conn = connect()
    cur = conn.cursor()
    cur.execute('''
            UPDATE Patient
            SET patFName=?, patLName=?, patBDate=?, patTelNo=?
            WHERE patID=?
        ''', (patFName, patLName, patBDate, patTelNo, patID))
    conn.commit()
    conn.close()

def delete_patient(patID): 
    conn = connect()
    cur = conn.cursor()
    cur.execute("DELETE FROM Patient WHERE patID=?", (patID,))
    conn.commit()
    conn.close()

# function consultation

def add_consultation(patID, docID, consultDate, diagnosis, prescription): 
    conn = connect()
    cur = conn.cursor()
    cur.execute('''
            INSERT INTO Consultation (patID, docID, consultDate, diagnosis, prescription)
            VALUES(?, ?, ? ,?, ?)
        ''', (patID, docID, consultDate, diagnosis, prescription))
    conn.commit()
    conn.close()

def get_all_consultations(): 
    return getall('Consultation')

def get_consultation(consultID):
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM Consultation WHERE consultID=?", (consultID,))
    row = cur.fetchone()
    conn.close()
    return row 

def update_consultation(consultID, patID, docID, consultDate, diagnosis, prescription): 
    conn = connect()
    cur = conn.cursor()
    cur.execute('''
            UPDATE Consultation
            SET patID=?, docID=?, consultDate=?, diagnosis=?, prescription=?
            WHERE consultID=?
        ''', (patID, docID, consultDate, diagnosis, prescription, consultID))
    conn.commit()
    conn.close()

def delete_consultation(consultID): 
    conn = connect()
    cur = conn.cursor()
    cur.execute("DELETE FROM Consultation WHERE consultID=?", (consultID,))
    conn.commit()
    conn.close()

# function users

def add_user(username, password, firstname, lastname, email): 
    conn = connect()
    cur = conn.cursor()
    cur.execute('''
            INSERT INTO Users (username, password, firstname, lastname, email)
            VALUES(?, ?, ? ,?, ?)
        ''', (username, password, firstname, lastname, email))
    conn.commit()
    conn.close()

def get_all_users(): 
    return getall('Users')

def get_user_by_id(userID):
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM Users WHERE userID=?", (userID,))
    row = cur.fetchone()
    conn.close()
    return row 

def get_user_by_username(username):
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM Users WHERE username=?", (username,))
    row = cur.fetchone()
    conn.close()
    return row 

def get_user_by_email(email):
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM Users WHERE email=?", (email,))
    row = cur.fetchone()
    conn.close()
    return row 

def update_users(userID, username, password, firstname, lastname, email): 
    conn = connect()
    cur = conn.cursor()
    cur.execute('''
            UPDATE Users
            SET username=?, password=?, firstname=?, lastname=?, email=?
            WHERE userID=?
        ''', (username, password, firstname, lastname, email, userID))
    conn.commit()
    conn.close()

def update_users_password(userID, password_hash): 
    conn = connect()
    cur = conn.cursor()
    cur.execute("UPDATE Users SET password=? WHERE userID=?", (password_hash, userID))
    conn.commit()
    conn.close()

def delete_users(userID): 
    conn = connect()
    cur = conn.cursor()
    cur.execute("DELETE FROM Users WHERE userID=?", (userID,))
    conn.commit()
    conn.close()




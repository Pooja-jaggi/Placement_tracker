import sqlite3
def connect():
    return sqlite3.connect("placement.db")
def create_tables():
    conn=connect()
    cursor=conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        cgpa REAL,
        skills TEXT
    )
    """)
    cursor.execute("""CREATE TABLE IF NOT EXISTS drives(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company TEXT,
        min_cgpa REAL,
        required_skills TEXT
    )
    """)
    conn.commit()
    conn.close()
def insert_student(name,cgpa,skills):
        conn=connect()
        cursor=conn.cursor()
        skills_text=",".join(skills)
        cursor.execute("INSERT INTO students (name, cgpa, skills) VALUES (?, ?, ?)", (name, cgpa, skills_text))
        conn.commit()
        conn.close()    

def get_all_students():
    conn=connect()
    cursor=conn.cursor()
    cursor.execute("SELECT name,cgpa,skills FROM students")
    rows=cursor.fetchall()
    students=[]
    for row in rows:
        student={
            "name": row[0],
            "cgpa": row[1],
            "skills": row[2].split(",")
        }
        students.append(student)
    conn.close()
    return students
def insert_drive(company,min_cgpa,required_skills):
    conn=connect()
    cursor=conn.cursor()
    skills_text=",".join(required_skills)
    cursor.execute("INSERT INTO drives(company,min_cgpa,required_skills)VALUES(?,?,?)",
                   (company,min_cgpa,skills_text)
    )
    conn.commit()
    conn.close()
def get_all_drives():
    conn=connect()
    cursor=conn.cursor()
    cursor.execute("SELECT company,min_cgpa,required_skills FROM drives")
    rows=cursor.fetchall()
    drives=[]
    for row in rows:
        drive={
            "company": row[0],
            "min_cgpa": row[1],
            "required_skills": row[2].split(",")
        }
        drives.append(drive)
    conn.close()
    return drives
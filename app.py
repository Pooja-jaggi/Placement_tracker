from database import create_tables
from database import insert_student,get_all_students
from database import insert_drive,get_all_drives
create_tables()
from flask import Flask,render_template
from flask import request
from flask import redirect
from logic import (
    add_student,
    add_drive,
    eligible_students_for_all_drives
)
from logic import find_student_by_name

app = Flask(__name__)
from database import insert_student,get_all_students
drives = []

# sample data (same as your main.py)
# add_student(students, "A", 7.0, ["html","css"])
# add_student(students, "B", 7.9, ["html","python"])
# add_student(students, "C", 8.0, ["html","css","python"])

# add_drive(drives, "Google", 7.5, ["html","css"])
# add_drive(drives, "Amazon", 7.0, ["python"])


@app.route("/")
def home():
    students=get_all_students()
    drives=get_all_drives()
    result = eligible_students_for_all_drives(students, drives)
    return render_template("index.html",result=result)
    print(drives)
@app.route("/student/<name>")
def student_detail(name):
    students=get_all_students()
    student=find_student_by_name(students,name)
    return render_template("student.html",student=student)

@app.route("/add_student",methods=["GET","POST"])
def add_student_page():
    error=None
    if request.method == "POST":
        name=request.form["name"]
        cgpa_text=request.form["cgpa"].strip()
        skills_text=request.form["skills"]
        if name=="" or cgpa_text=="" or skills_text=="":
            error="All fields are required"
        else:
            try :
                cgpa=float(cgpa_text)
                skills=[s.strip() for s in skills_text.split(",")]
                insert_student(name,cgpa,skills)
                return redirect("/students")
            except ValueError:
                error="CGPA must be a number"
    return render_template("add_student.html", error=error)
@app.route("/add_drive",methods=["GET","POST"])
def add_drive_page():
    if request.method=="POST":
        company=request.form["company"]
        min_cgpa_text=request.form['min.cgpa']
        skills_text=request.form["skills"]
        min_cgpa=float(min_cgpa_text)
        skills=[s.strip() for s in skills_text.split(",")]
        insert_drive(company,min_cgpa,skills)
        if company=="" or min_cgpa_text==""or skills_text=="":
            return "all fields are required"
        return redirect("/")  
    return render_template("add_drive.html")  
@app.route("/students")
def view_students():
    students=get_all_students()
    return render_template("students.html",students=students)
@app.route("/delete_students/<name>")
def delete_student(name):
    delete_student_by_name(students,name)
    return redirect("/students")
@app.route("/edit_students/<name>", methods=["GET", "POST"])
def edit_student(name):
    student=find_student_by_name(students,name)
    if request.method=="POST":
        new_cgpa=float(request.form["cgpa"])
        skills_text=request.form["skills"]
        new_skills=[s.strip() for s in skills_text.split(",")]
        update_students(students,name,new_cgpa,new_skills)
        return redirect("/students")
    return render_template("edit_student.html",student=student)
@app.route("/search")
def search_student():
    name=request.args.get("name")
    student=find_student_by_name(students,name)
    return render_template("student.html",student=student)
    
if __name__ == "__main__":
    app.run(debug=False)


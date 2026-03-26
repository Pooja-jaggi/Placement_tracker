def find_student_by_name(students,name):
    for student in students:
        if student["name"]==name:
            return student
    return None
    
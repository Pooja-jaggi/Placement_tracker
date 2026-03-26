from logic import add_student,add_drive,eligible_students_for_all_drives
students=[]
drives=[]
add_student(students,"A",7.0,["html","css"])
add_student(students,"B",7.9,["html","python"])
add_student(students,"C",8.0,["html","css","python"])

add_drive(drives,"google",7.5,["html","css"])
result=eligible_students_for_all_drives(students,drives)
print(result)


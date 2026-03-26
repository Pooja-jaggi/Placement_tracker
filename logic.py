def eligible_students(students,drive):
    result=[]
    i=0
    while i<len(students):
        student=students[i]
        if student['cgpa']>=drive["min_cgpa"]:
            ok=True
            j=0
            while j<len(drive["required_skills"]):
                if drive["required_skills"][j] not in student["skills"]:
                    ok=False
                    break
                j+=1
            if ok:
                result.append(student["name"])
        i+=1
    return result
def add_student(students,name,cgpa,skills):
   student={}
   student["name"]=name
   student["cgpa"]=cgpa
   student["skills"]=skills
   students.append(student)
   
def add_drive(drives,company,min_cgpa,required_skills):
   drive={}
   drive["company"]=company
   drive["min_cgpa"]=min_cgpa
   drive["required_skills"]=required_skills
   drives.append(drive)
   
def eligible_students_for_all_drives(students,drives):
   result=[]
   i=0
   while i<len(drives):
      drive=drives[i]
      names=eligible_students(students,drive)
      item={}
      item["company"]=drive["company"]
      item["eligible"]=names
      result.append(item)
      i+=1
   return result
def find_student_by_name(students,name):
    for student in students:
        if student["name"]==name:
            return student
    return None
def delete_student_by_name(students,name):
    i=0
    while i<len(students):
        if students[i]["name"]==name:
            students.pop(i)
            return  True 
        i=i+1
        return False
def update_students(students,name,new_cgpa,new_skills):
    i=0
    while i<len(students):
        if students[i]["name"]==name:
            students[i]["cgpa"]=new_cgpa
            students[i]["skills"]=new_skills
            return True
        i=i+1
        return False 
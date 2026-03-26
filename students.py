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
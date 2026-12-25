# tee ratkaisu tänne
student_data=input("Student information: ")
exercise_data=input("Exercises completed: ")
exam_data=input("Exam points: ")
course_data=input("Course information: ")
print("Results written to files results.txt and results.csv")
def student(student_data):
    dic_student={}
    with open(student_data) as file:
        for line in file:
            part=line.strip().split(";")
            if part[0]=="id":
                continue
            key=part[0]
            value=f"{part[1]} {part[2]}"
            dic_student[key]=value
    return dic_student
def exercise(exercise_data):
    with open(exercise_data) as file:
        dic_exercise={}
        for line in file:
            part=line.strip().split(";")
            if part[0]=="id":
                pass
            else:
                key=part[0]
                esum=0
                for point in part[1:]:
                    esum+=int(point)
                dic_exercise[key]=esum
    return dic_exercise
def exam(exam_data):
    with open(exam_data) as file:
        dic_exam={}
        for line in file:
            part=line.strip().split(";")
            if part[0]=="id":
                pass
            else:
                key=part[0]
                esum=0
                for point in part[1:]:
                    esum+=int(point)
                dic_exam[key]=esum
    return dic_exam
def point(points):
    list=[15,18,21,24,28]
    point=0
    for i in range (0,5):
        if points<list[i]:
            break
        i+=1
    point=i
    return point
def course(course_data):
    with open (course_data) as file:
        dic_course={}
        for line in file:
            parts=line.strip().split(": ")
            dic_course[parts[0]]=parts[1]
    return dic_course
with (open("results.txt","w") as file,
     open("results.csv","w") as file1):
    dic_course=course(course_data)
    line=f"{dic_course["name"]}, {dic_course["study credits"]} credits"
    number=len(line)
    file.write(line+"\n")
    file.write("="*number+"\n")
    col1="name"
    col2="exec_nbr"
    col3="exec_pts."
    col4="exm_pts."
    col5="tot_pts."
    col6="grade"
    line1=f"{col1:30}{col2:10}{col3:10}{col4:10}{col5:10}{col6:<10}"
    file.write(line1+"\n")
    dic_student=student(student_data)
    print(dic_student)
    dic_exercise=exercise(exercise_data)
    print(dic_exercise)
    dic_exam=exam(exam_data)
    print(dic_exam)
    exec_nbr=0
    exec_pts=0
    exm_pts=0
    tot_pts=0
    grade=0
    for id, name in dic_student.items():
        if id in dic_exercise:
            exec_nbr=dic_exercise[id]
            exec_pts=dic_exercise[id]//4
        if id in dic_exam:
            exm_pts=dic_exam[id]
            tot_pts=exec_pts+exm_pts
            grade= point(tot_pts)
        line2=f"{name:30}{exec_nbr:<10}{exec_pts:<10}{exm_pts:<10}{tot_pts:<10}{grade:<10}"
        file.write(line2+"\n")
        line3=f"{id};{name};{grade}"
        file1.write(line3+"\n")



    








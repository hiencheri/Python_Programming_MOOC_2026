# write your solution here
student_infor=input("Student information: ")
exercises_infor=input("Exercises completed: ")
exam_infor=input("Exam points: ")
names={}
with open(student_infor) as file:
    for row in file:
        parts=row.split(";")
        if parts[0]=="id":
            continue
        names[parts[0]]=f"{parts[1]} {parts[2].strip()}"
exercises={}
with open(exercises_infor) as file:
    for row in file:
        parts=row.split(";")
        if parts[0]=="id":
            continue
        sum=0
        for i in range(1,8):
            sum+=int(parts[i])
        exercise_points=(sum/40*100)//10
        exercises[parts[0]]=exercise_points
exam={}
with open(exam_infor) as file:
    for row in file:
        parts=row.split(";")
        if parts[0]=="id":
            continue
        exam[parts[0]]=int(parts[1])+int(parts[2])+int(parts[3])
dic={}
for id_student,name in names.items():
    grade=exercises[id_student]+exam[id_student]
    if grade<15:
        final_grade=0
    elif grade<18:
        final_grade=1
    elif grade<21:
        final_grade=2
    elif grade<24:
        final_grade=3
    elif grade<28:
        final_grade=4
    else:
        final_grade=5
    print(f"{name} {final_grade}")
        



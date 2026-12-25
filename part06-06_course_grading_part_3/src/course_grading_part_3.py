# tee ratkaisu tänne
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
        exercises[parts[0]]=sum
exam={}
with open(exam_infor) as file:
    for row in file:
        parts=row.split(";")
        if parts[0]=="id":
            continue
        exam[parts[0]]=int(parts[1])+int(parts[2])+int(parts[3])
def grade(points):
    a=0
    list=[15,18,21,24,28]
    while a<5 and points>=list[a]:
        a+=1
    return a
def to_point(number_exercise):
    return number_exercise//4

col1="name"
col2="exec_nbr"
col3="exec_pts."
col4="exm_pts."
col5="tot_pts."
col6="grade"
print(f"{col1:30}{col2:10}{col3:10}{col4:10}{col5:10}{col6:10}")

for id_student,name in names.items():
    points=to_point(exercises[id_student])+exam[id_student]
    print(f"{name:30}{exercises[id_student]:<10}{to_point(exercises[id_student]):<10}{exam[id_student]:<10}{points:<10}{grade(points):<10}")

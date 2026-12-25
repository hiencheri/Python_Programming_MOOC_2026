# Write your solution here
import math
sum_points=[]
grade0=[]
grade1=[]
grade2=[]
grade3=[]
grade4=[]
grade5=[]
while True:
    number=input("Exam points and exercises completed:  ")
    if number =="":
        break
    list=number.split()
    exam_point=int(list[0])
    exercises_completed=int(list[1])
    sum_point=exam_point+math.floor(0.1*(exercises_completed))
    sum_points.append(sum_point)    
    if exam_point <10 or sum_point <=14:
        grade0.append(sum_point)
    elif sum_point <=17:
        grade1.append(sum_point)
    elif sum_point <=20:
        grade2.append(sum_point)
    elif sum_point <=23:
        grade3.append(sum_point)
    elif sum_point <=27:
        grade4.append(sum_point)
    else:
        grade5.append(sum_point)    
print("Statistics:")
print(f"Points average: {sum(sum_points)/len(sum_points)}")
pass_percentage=(len(sum_points)-len(grade0))*100/len(sum_points)
print(f"Pass percentage:{pass_percentage: .1f}")
print("Grade distribution:")
print(f"5: {"*"*len(grade5)}")
print(f"4: {"*"*len(grade4)}")
print(f"3: {"*"*len(grade3)}")
print(f"2: {"*"*len(grade2)}")
print(f"1: {"*"*len(grade1)}")
print(f"0: {"*"*len(grade0)}")
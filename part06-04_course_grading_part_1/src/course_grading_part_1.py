# write your solution here
student_info=input("Student information: ")
exercise_data=input("Exercises completed: ")
name={}
with open(student_info) as file:
    for line in file:
        parts=line.split(";")
        key=parts[0]
        if key=="id":
            continue
        name[key]=parts[1].strip()+" "+ parts[2].strip()
    
exercises={}
with open(exercise_data) as new_file:
    for row in new_file:
        new_row=row.split(";")
        if new_row[0]=="id":
            continue
        exercises[new_row[0]]=int(new_row[1])+int(new_row[2])+int(new_row[3])+int(new_row[4])+int(new_row[5])+int(new_row[6])+int(new_row[7])
for key, full_name in name.items():
    if key in exercises:
        total_exercise=exercises[key]
        print(f"{full_name} {total_exercise}")


            
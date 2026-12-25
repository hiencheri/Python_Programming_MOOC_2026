# Write your solution here
def add_student(students:dict,name:str):
    students[name]={}
def print_student(students,name:str):
    if name not in students:
        print(f"{name}: no such person in the database")
    else:
        number = len(students[name])
        print(name+":")
        if number==0:
            print(f" no completed courses")
        else:
            print(f" {number} completed courses:")
            sum=0
            for key, value in (students[name]).items():
                print(f"  {key} {value}")
                sum+=value
            print(f" average grade {sum/number}")
        
def add_course(students:dict, name:str,completion: tuple):
    courses=students[name]
    course_name=completion[0]
    grade=completion[1]
    if grade==0:
        pass
    else:
        if completion[0] not in courses:
            students[name][completion[0]]=completion[1]
        else:
            if completion[1]>students[name][completion[0]]:
                students[name][completion[0]]=completion[1]    
                
def summary(students:dict):
    print(f"students {len(students)}")
    most_course=0
    best_average=0
    for key,value in students.items():
        if len(value)>most_course:
            most_course=len(value)
            person=key
        total_grade=0
        for k,v in value.items():
            total_grade+=v
        average=total_grade/len(value)
        if average>best_average:
            best_average=average
            best_average_person=key
        
    print(f"most courses completed {most_course} {person}")
    print(f"best average grade {best_average} {best_average_person}")


if __name__=="__main__":
    students = {}
    add_student(students, "Peter")
    add_student(students, "Eliza")
    add_course(students, "Peter", ("Data Structures and Algorithms", 1))
    add_course(students, "Peter", ("Introduction to Programming", 1))
    add_course(students, "Peter", ("Advanced Course in Programming", 1))
    add_course(students, "Eliza", ("Introduction to Programming", 5))
    add_course(students, "Eliza", ("Introduction to Computer Science", 4))
    summary(students)
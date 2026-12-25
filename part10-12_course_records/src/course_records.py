# tee ratkaisusi tänne
class CourseApplication:
    def __init__(self):
        self._course_data = Courses()
    def help(self):
        print("1 add course")
        print("2 get course data")
        print("3 statistics")
        print("0 exit")
    def add_course(self):
        name_course =input("course: ")
        grade =int(input("grade: "))
        credits =int(input("credits: "))
        self._course_data.add_course(name_course, grade, credits)
    def get_course_data(self):
        name_course=input("course: ")
        if name_course not in self._course_data._courses:
            print("no entry for this course")
        else:
            print(f"{name_course} ({self._course_data._courses[name_course][1]} cr) grade {self._course_data._courses[name_course][0]}")
    def statistics(self):
        print(f"{self._course_data._courses_number} completed courses, a total of {self._course_data._credits} credits")
        mean=self._course_data._total_grade/self._course_data._courses_number
        print(f"mean {mean:.1f}")
        print("grade distribution")
        for i in range(5,0,-1):
            if i not in self._course_data._grades:
                print(f"{i}:")
            else:
                print(f"{i}: {self._course_data._grades[i]*"x"}")

    def execute(self):
        self.help()
        while True:
            command=input("command: ")
            if command=="0":
                break
            elif command=="1":
                self.add_course()
            elif command=="2":
                self.get_course_data()
            elif command =="3":
                self.statistics()
            else:
                self.help()
class Courses:
    def __init__(self):
        self._courses={}
        self._courses_number=0
        self._credits=0
        self._total_grade=0
        self._grades={}
    def add_course(self, name_course:str, grade:int, credits:int):
        if name_course not in self._courses:
            self._courses[name_course]=[grade, credits]
            self._courses_number+=1
            self._credits+=credits
            self._total_grade+=grade
            if grade not in self._grades:
                self._grades[grade]=1
            else:
                self._grades[grade]+=1
        else:
            if self._courses[name_course][0]>= grade:
                return
            else:
                self._total_grade+=grade-self._courses[name_course][0]
                self._grades[self._courses[name_course][0]]-=1
                self._courses[name_course][0]=grade
                if grade not in self._grades:
                    self._grades[grade]=1
                else:
                    self._grades[grade]+=1

data = CourseApplication()
data.execute()

    
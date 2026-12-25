from functools import reduce

class CourseAttempt:
    def __init__(self, course_name: str, grade: int, credits: int):
        self.course_name = course_name
        self.grade = grade
        self.credits = credits

    def __str__(self):
        return f"{self.course_name} ({self.credits} cr) grade {self.grade}"

# Write your solution
from functools import reduce
def sum_of_all_credits(attempts: list):
    def helper_sum(credits_sum, attempt:CourseAttempt ):
        return credits_sum + attempt.credits
    return reduce(helper_sum, attempts, 0)
def sum_of_passed_credits(attempts: list):
    new_list=filter(lambda attempt: attempt.grade>=1, attempts)
    return reduce(lambda sum_credit, item: sum_credit+ item.credits, new_list, 0)
def average(attempts: list):
    new_list=list(filter(lambda attempt: attempt.grade>=1, attempts))
    sum_list=reduce(lambda sum_grade, item: sum_grade+item.grade, new_list, 0)
    mean=sum_list/len(new_list)
    return float(f"{mean:.1f}")



if __name__ =="__main__":
    s1 = CourseAttempt("Introduction to Programming", 5, 5)
    s2 = CourseAttempt("Advanced Course in Programming", 0, 4)
    s3 = CourseAttempt("Data Structures and Algorithms", 3, 10)
    ag = average([s1, s2, s3])
    print(ag)
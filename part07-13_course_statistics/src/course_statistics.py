# Write your solution here
import urllib.request
import json
import math
def retrieve_all():
    my_request=urllib.request.urlopen("https://studies.cs.helsinki.fi/stats-mock/api/courses")
    data=my_request.read()
    courses=json.loads(data)
    list_course=[]
    for course in courses:
        flag=course["enabled"]
        if flag == True:
            ful_name=course["fullName"]
            name=course["name"]
            year=course["year"]
            exercise=sum(course["exercises"])           
            list_course.append((ful_name,name,year,exercise))          
        else:
            continue
    return list_course
def retrieve_course(course_name: str):
    url="https://studies.cs.helsinki.fi/stats-mock/api/courses/****/stats"
    index=url.find("*")
    url_1=url[:index]
    url=url_1+course_name+"/stats"
    my_link=urllib.request.urlopen(url)
    course_data = my_link.read()
    my_course = json.loads(course_data)
    list_student=[]
    sum_hours=0
    sum_exercise=0
    list_week=["0","1","2","3"]
    result={}
    for key, value in my_course.items():
        student=value["students"]
        list_student.append(student)
        hour=value["hour_total"]
        sum_hours+=hour
        exercise=value["exercise_total"]
        sum_exercise+=exercise
    result["weeks"]=len(list_student)
    result["students"]=max(list_student)
    result["hours"]=sum_hours
    result["hours_average"]=sum_hours//max(list_student)
    result["exercises"]=sum_exercise
    result["exercises_average"]=sum_exercise//max(list_student)
    return result

if __name__ == "__main__":
    print(retrieve_all())
    x=retrieve_course("docker2019")
    print(x)

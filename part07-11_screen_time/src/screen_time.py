# Write your solution here
from datetime import datetime,timedelta

file_name=input("Filename: ")
start_date=input("Starting date: ")
date=datetime.strptime(start_date,"%d.%m.%Y")
one_day=timedelta(days=1)    
days=int(input("How many days: "))
print("Please type in screen time in minutes on each day (TV computer mobile):")
dic={}
minutes=0
for i in range(0,days):    
    key=datetime.strftime((date+i*one_day),"%d.%m.%Y")
    dayi=input(f"Screen time {key}: ")
    dic[key]=dayi.strip().replace(" ","/")
    parts=dayi.strip().split(" ")
    for item in parts:
        minutes+=int(item)
print(f"Data stored in file {file_name}")
with open(file_name,"w") as file:
    line_1=f"Time period: {datetime.strftime((date),"%d.%m.%Y")}-{datetime.strftime(date+(days-1)*one_day,"%d.%m.%Y")}"
    file.write(line_1+"\n")        
    line_2=f"Total minutes: {minutes}"
    file.write(line_2+"\n")
    line_3=f"Average minutes: {minutes/days}"
    file.write(line_3+"\n")
    for key,value in dic.items():
        line=f"{key}: {value}"
        file.write(line+"\n")


    
    
        








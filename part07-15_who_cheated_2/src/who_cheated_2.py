# Write your solution here
import csv
from datetime import datetime,timedelta
def load_file():
    with open("start_times.csv") as file1, open("submissions.csv") as file2:
        dic_start={}
        for line in csv.reader(file1, delimiter=";"):
            name=line[0]
            time=datetime.strptime(line[-1],"%H:%M")
            dic_start[name]=time
        dic_end={}
        for line in csv.reader(file2,delimiter=";"):
            name=line[0]
            time_end=datetime.strptime(line[-1],"%H:%M")
            task=line[1]
            point=int(line[2])
            if name in dic_start and time_end-dic_start[name]>timedelta(hours=3):
                continue
            else:
                if name not in dic_end:
                    dic_end[name]={}                    
                    dic_end[name][task]=point
                else:
                    if task not in dic_end[name] or point> dic_end[name][task]:
                        dic_end[name][task]=point
        return dic_end
def final_points():
    dic_end=load_file()
    dic_point={}
    for name,tasks in dic_end.items():
        sum_point=0
        for task in tasks:
            sum_point+=dic_end[name][task]
        dic_point[name]=sum_point
    return dic_point
if __name__ =="__main__":
    print(final_points())





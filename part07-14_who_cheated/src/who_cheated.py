# Write your solution here
from datetime import datetime,timedelta
def cheaters():
    with (open("start_times.csv") as file1,
         open("submissions.csv") as file2):
        dic_start={}
        for line in file1:
            parts=line.strip().split(";")
            dic_start[parts[0]]=datetime.strptime(parts[1],"%H:%M")
        dic_sub={}
        cheat=[]
        list_name=[]
        for line in file2:
            parts=line.strip().split(";")
            name=parts[0]
            time_end=datetime.strptime(parts[-1],"%H:%M")
            if name not in cheat and name in dic_start and dic_start[name] + timedelta(hours=3)<time_end:
                cheat.append(name)
        return cheat
if __name__ =="__main__":
    print(cheaters())


                




        


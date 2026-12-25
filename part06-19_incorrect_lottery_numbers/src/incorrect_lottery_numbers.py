# Write your solution here
def filter_incorrect():
    with (open("lottery_numbers.csv") as file1,
         open("correct_numbers.csv","w") as file2):        
        for line in file1:            
            parts=line.strip().split(";")
            week=parts[0].split(" ")
            try:
                number_week=int(week[1])
            except ValueError:
                continue
            list = parts[1].split(",")
            numbers=len(list)               
            if numbers !=7:
                continue
            match=True
            for item in list:
                try:
                    if int(item) <1 or int(item) >39:
                        match=False
                        break                    
                    if list.count(item)>1:
                        match=False
                        break
                except ValueError:
                    match=False
                    break                            
            if match:                    
                file2.write(line)        
            
if __name__ =="__main__":
    filter_incorrect()
            





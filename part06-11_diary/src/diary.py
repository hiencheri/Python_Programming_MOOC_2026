# Write your solution here
def add(function):
    entry=input("Diary entry: ")
    with open("diary.txt", "a") as file:
        file.write(f"{entry}\n")
    print("Diary saved")
def read(function):
    print("Entries:")
    with open("diary.txt") as file:
        for line in file:
            parts=line.strip()
            print(parts)



        
while True:
    print("1 - add an entry, 2 - read entries, 0 - quit")
    function=input("Function: ")
    if function=="0":
        break
    if function=="1":
        add(function)
    elif function=="2":
        read(function)
print("Bye now!")
    

# Write your solution here
dic={}
while True:
    command=int(input("command (1 search, 2 add, 3 quit): "))
    if command==3:
        break
    elif command==2:
        name=input("name: ")
        number=input("number: ")
        print("ok!")
        dic[name]=number
    elif command==1:
        name=input("name: ")
        if name not in dic:
            print("no number")
        else:
            print(dic[name])          
print("quitting...")

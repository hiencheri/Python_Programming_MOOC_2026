# Write your solution here
def add():
    with open("dictionary.txt","a") as file:    
        finnish=input("The word in Finnish: ")
        english=input("The word in English: ")
        line=f"{finnish}:{english}\n"
        file.write(line)
        print("Dictionary entry added")
def search():
    search=input("Search term: ")
    with open("dictionary.txt") as file:
        result=[]
        for line in file:
            parts=line.strip().split(":")
            if search in parts[0] or search in parts[1]:
                result.append(f"{parts[0]} - {parts[1]}")
        return result     
while True:
    print("1 - Add word, 2 - Search, 3 - Quit")
    function=input("Function: ")
    if function=="3":
        break
    elif function=="1":
        add()
    else:
        find=search()
        for item in find:
            print(item)
print("Bye!")




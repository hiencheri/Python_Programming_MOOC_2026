# Write your solution here
def search(dic):
    name=input("name: ")
    if name not in dic:
        print("no number")
    else:
        for number in dic[name]:
            print(number)
def add(dic):
    name=input("name: ")
    number=input("number: ")
    if name not in dic:
        dic[name]=[number]
    else:
        dic[name].append(number)
    print("ok!")

def main():
    dic={}
    while True:
        cmd=int(input("command (1 search, 2 add, 3 quit): "))
        if cmd==3:
            break
        elif cmd==1:
            search(dic)
        elif cmd==2:
            add(dic)
    print("quitting...")
main()


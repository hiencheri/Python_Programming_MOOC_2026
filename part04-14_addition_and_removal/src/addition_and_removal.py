# Write your solution here
print("The list is now []")
list=[]
i=1
while True:
    action=input("a(d)d, (r)emove or e(x)it: ")
    if action=="x":
        break
    if action=="d":
        list.append(i)
        print(f"The list is now {list}")
        i+=1
    if action=="r":
        list.pop(-1)
        print(f"The list is now {list}")
        i-=1
print("Bye!")
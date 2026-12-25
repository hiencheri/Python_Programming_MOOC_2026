# Write your solution here
number=int(input("How many items: "))
i=1
list=[]
while i<=number:
    item=int(input(f"Item {i}: "))
    list.append(item)
    i+=1
print(list)

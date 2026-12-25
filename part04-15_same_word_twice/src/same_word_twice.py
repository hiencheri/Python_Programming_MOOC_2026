# Write your solution here
list=[]
i=0
while True:
    word=input("Word: ")
    if word in list:
        break
    list.append(word)
    i+=1
print(f" You typed in {i} different words")

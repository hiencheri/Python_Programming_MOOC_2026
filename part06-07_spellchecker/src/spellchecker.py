# write your solution here
list=[]
with open("wordlist.txt") as file:
    for row in file:
        row=row.strip()
        list.append(row)
text=input("Write text: ")
word=text.split()
for i in range(len(word)):
    if word[i].lower() in list:
        print(f"{word[i]} ",end="")
    else:
        print(f"*{word[i]}* ",end="")
    
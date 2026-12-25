# Write your solution here
from difflib import get_close_matches
with open("wordlist.txt") as file:
    library_word=[]
    for line in file:
        parts=line.strip().lower()
        library_word.append(parts)
text=input("Write text: ")
words=text.split(" ")
list_word=[]
wrong_word=[]
for word in words:
    if word.lower() in library_word:
        list_word.append(word)
    else:
        list_word.append(f"*{word}*")
        wrong_word.append(word)
word=" ".join(list_word)
print(word)
print("suggestions:")
for word in wrong_word:
    close_word=get_close_matches(word,library_word)
    value=", ".join(close_word)
    print(f"{word}: {value}")


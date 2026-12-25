# WRITE YOUR SOLUTION HERE:
import string
def most_common_words(filename: str, lower_limit: int):
    dic_words={}
    list_words=[]
    with open(filename) as file:
        for line in file:
            line="".join([char for char in line if char not in string.punctuation])
            parts=line.strip().split(" ")
            list_words+=parts
    return {word: list_words.count(word) for word in list_words if list_words.count(word)>=lower_limit}
if __name__ =="__main__":
    x= most_common_words("comprehensions.txt", 3)
    print(x)

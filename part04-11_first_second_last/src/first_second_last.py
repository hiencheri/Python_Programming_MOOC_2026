# Write your solution here
def first_word(sentence):
    space=sentence.find(" ")
    if space>-1:
        return sentence[:space]
       
def second_word(sentence):
    space=sentence.find(" ")
    if space>-1:
        sentence=sentence[space+1:]
        space2=sentence.find(" ")
        if space2>-1:
            return sentence[:space2]
        if space2==-1:
            return sentence
def last_word(sentence):
    space=sentence.find(" ")
    while True:
        space=sentence.find(" ")
        if space==-1:
            break
        else:
            sentence=sentence[space+1:]
    return sentence


# You can test your function by calling it within the following block
if __name__ == "__main__":
    sentence = "first second"
    print(first_word(sentence))
    print(second_word(sentence))
    print(last_word(sentence))
    
# Write your solution here

def separate_characters(my_string: str):  
    import string  
    asc=""
    pun=""
    other=""
    for char in my_string:
        if char in string.ascii_letters:
            asc+=char
        elif char in string.punctuation:
            pun+=char
        else:
            other+=char
    return (asc,pun,other)

if __name__ == "__main__":
    parts = separate_characters("Olé!!! Hey, are ümläüts wörking?")
    print(parts[0])
    print(parts[1])
    print(parts[2])

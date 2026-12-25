# Write your solution here
from string import ascii_uppercase,ascii_lowercase,digits
def change_case(orig_string: str):
    new_string=""
    for char in orig_string:
        if char in ascii_uppercase:
            new_string+=char.lower()
        elif char in ascii_lowercase:
            new_string+=char.upper()
        else:
            new_string+=char
    return new_string
def split_in_half(orig_string: str):
    part1=orig_string[:(len(orig_string)//2)]
    part2=orig_string[(len(orig_string)//2):]
    return (part1,part2)
def remove_special_characters(orig_string: str):
    new_str=""
    for char in orig_string:
        if char==" " or char in ascii_uppercase or char in ascii_lowercase or char in digits:
            new_str+=char
        else:
            continue
    return new_str
if __name__ =="__main__":
    my_string = "Well hello there!"
    print(change_case(my_string))
    p1, p2 = split_in_half(my_string)
    print(p1)
    print(p2)
    m2 = remove_special_characters("This is a test, lets see how it goes!!!11!")
    print(m2)
    




# Write your solution here
import re
def is_dotw(my_string: str):
    return True if re.search("Mon|Tue|Wed|Thu|Fri|Sat|Sun", my_string) else False
def all_vowels(my_string: str):
    for char in my_string:
        if not re.search("[aeuio]", char):
            return False
    return True
def time_of_day(my_string: str):
    if len(my_string)!=8:
        return False
    elif my_string[2] !=":" or my_string[5]!=":":
        return False
    else:
        parts=my_string.split(":")
        if not (re.search("[0-1][0-9]", parts[0]) or re.search("[2-2][0-3]", parts[0])):
            return False
        for item in parts[1:3]:
            if not re.search("[0-5][0-9]", item):
                return False
        return True


if __name__ =="__main__":
 
    print(time_of_day("25:15:01"))
   
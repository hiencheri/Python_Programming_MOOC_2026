# Write your solution here
def no_vowels(my_string:str):
    vowel=["a","e","u","i","o"]
    for item in my_string:
        if item in vowel:
            my_string=my_string.replace(item,"")
    return my_string
if __name__=="__main__":
    my_string="this is an example"
    print(no_vowels(my_string))
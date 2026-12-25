# Write your solution here
def most_common_character(my_string: str):
    char=my_string[0]
    for item in my_string:
        if my_string.count(item)>my_string.count(char[0]):
            char=char[1:]+item
        elif my_string.count(item)==my_string.count(char[0]):
            continue
    return char
if __name__ == "__main__":
    my_string="exemplaryelementary"
    print(most_common_character(my_string))



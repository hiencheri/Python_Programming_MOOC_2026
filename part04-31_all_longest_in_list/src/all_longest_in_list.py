# Write your solution here
def all_the_longest(my_list: list):
    list=[]
    longest=[]
    for item in my_list:
        list.append(len(item))
    for item in my_list:
        if len(item)==max(list):
            longest.append(item)
    return longest   

if __name__=="__main__":
    my_list=["adele", "mark", "dorothy", "tim", "dddeees", "richard"]
    result=all_the_longest(my_list)
    print(result)
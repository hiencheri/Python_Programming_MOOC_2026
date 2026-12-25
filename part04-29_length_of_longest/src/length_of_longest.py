# Write your solution here
def length_of_longest(my_list: str):
    long=[]
    for item in my_list:
        long.append(len(item))
    return max(long)
if __name__=="__main__":
    my_list=["adele", "mark", "dorothy", "tim", "hedy", "richard"]
    result=length_of_longest(my_list)
    print(result)
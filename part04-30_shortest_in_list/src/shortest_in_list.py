# Write your solution here
def shortest(my_list: list):
    i=0
    short=my_list[0]
    while i<len(my_list)-1:
        if len(my_list[i+1])<len(short):
            short=my_list[i+1]
        i+=1
    return short
if __name__=="__main__":
    my_list=["adele", "mark", "dorothy", "tim", "hedy", "richard"]
    result=shortest(my_list)
    print(result)




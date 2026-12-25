# Write your solution here
def even_numbers(my_list: list):
    list=[]
    for item in my_list:
        if item %2 ==0:
            list.append(item)
    return list
if __name__=="__main__":
    my_list=[1, 2, 3, 4, 6]
    new_list=even_numbers(my_list)
    print("original", my_list)
    print("new", new_list)
        

# Write your solution here
def longest_series_of_neighbours(my_list:list):
    longest=1
    new_list=[my_list[0]]
    for i in range(1,len(my_list)):
        if my_list[i]-new_list[-1]==1 or my_list[i]-new_list[-1]==-1:
            new_list.append(my_list[i])
        else:
            new_list=[my_list[i]]
        if len(new_list)>longest:
            longest=len(new_list)
    return longest
if __name__=="__main__":
    my_list=[1, 2, 5, 7, 6, 5, 6, 3, 4, 1, 0]
    print(longest_series_of_neighbours(my_list))


# WRITE YOUR SOLUTION HERE:
class ListHelper:
    @classmethod
    def greatest_frequency(cls,my_list: list):
        unique_dic={}
        for number in my_list:
            if number not in unique_dic:
                unique_dic[number]=1
            else:
                unique_dic[number]+=1
        greatest_frequency=my_list[0]
        counts=0
        for key, value in unique_dic.items():
            if value>counts:
                counts=value
                greatest_frequency=key
        return greatest_frequency
    @classmethod
    def doubles(cls, my_list: list):
        unique_dic={}
        for number in my_list:
            if number not in unique_dic:
                unique_dic[number]=1
            else:
                unique_dic[number]+=1
        result=0
        for key,value in unique_dic.items():
            if value>=2:
                result+=1
        return result

if __name__ =="__main__":
    numbers = [1, 1, 2, 1, 3, 3, 4, 5, 5, 5, 6, 5, 5, 5]
    print(ListHelper.greatest_frequency(numbers))
    print(ListHelper.doubles(numbers))
#     5
#   3
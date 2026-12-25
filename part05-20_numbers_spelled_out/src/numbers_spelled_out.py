# Write your solution here
def dict_of_numbers():
    dic={0:"zero",1:"one",2:"two",3:"three",4:"four",5:"five",6:"six", 7:"seven",8:"eight",9:"nine",10:"ten",11:"eleven",12:"twelve",13:"thirteen",15: "fifteen", 18: "eighteen",20:"twenty",30:"thirty",40:"forty",50:"fifty",60:"sixty",70: "seventy",80:"eighty",90:"ninety"} 
    for number in range(14,100):
        hang_don_vi=number%10
        hang_chuc=(number//10)*10
        if number in dic:
            continue
        elif number<20:
            dic[number]=f"{dic[hang_don_vi]}teen"
        else:
            dic[number]=f"{dic[hang_chuc]}-{dic[hang_don_vi]}"
    return dic
if __name__=="__main__":
    numbers = dict_of_numbers()
    print(numbers[80])



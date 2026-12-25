# Write your solution here
def generate_strong_password(length:int, string_num:bool, string_pun:bool):
    from string import ascii_lowercase    
    from random import randint
    from random import shuffle
    from random import choice
    number=str(randint(0,9))
    pool_letter=ascii_lowercase
    pool_num=""
    for i in range(10):
        pool_num+=str(i)    
    pool_pun="!?=+-()#"
    password=[]
    password.append(choice(ascii_lowercase))
    count=0
    if string_pun==True:
        password.append(choice(pool_pun))
        count+=1
    if string_num == True:
        password.append(number)
        count+=1
    for i in range(length-count-1):
        if string_num==True and string_pun==True:
            password.append(choice(pool_letter+pool_num+pool_pun))
        elif string_num==True and string_pun==False:
            password.append(choice(pool_letter+pool_num))
        elif string_num==False and string_pun==True:
            password.append(choice(pool_letter+pool_pun))
        else:
            password.append(choice(pool_letter))
    shuffle(password)
    word=""
    for item in password:
        word+=item
    return word
if __name__ =="__main__":
    for i in range(10):
        print(generate_strong_password(8, False, False))





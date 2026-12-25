# Write your solution here
def words(n: int, beginning: str):
    from random import choice,sample
    result=[]
    with open("words.txt") as file:
        list_file=[]
        for line in file:
            parts=line.strip()
            if parts.startswith(beginning) and parts not in list_file:
                list_file.append(parts)
    if len(list_file)<n:
        raise ValueError
    else:
        result=sample(list_file,n)
    return result
if __name__ =="__main__":
    word_list = words(4, "can")
    for word in word_list:
        print(word)
            

    
        

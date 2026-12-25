# Write your solution here
def invert(dictionary: dict):
    new_dic={}
    for key, value in dictionary.items():
        new_dic[value]=key
    dictionary.clear()
    for k,v in new_dic.items():
        dictionary[k]=v
if __name__=="__main__":
    s = {1: "first", 2: "second", 3: "third", 4: "fourth"}
    invert(s)
    print(s)
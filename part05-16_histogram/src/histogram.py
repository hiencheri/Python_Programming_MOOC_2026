# Write your solution here
def histogram(string):
    dic={}
    for leter in string:
        if leter not in dic:
            dic[leter]=0
        dic[leter]+=1
    for key, value in dic.items():
        print(f"{key} {value*("*")}")
if __name__=="__main__":
    histogram("statistically")


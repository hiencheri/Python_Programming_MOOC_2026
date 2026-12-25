# Write your solution here
def factorials(n: int):
    dic={}
    for number in range (1,n+1):
        fac=1
        for i in range(1,number+1):
            fac*=i
        dic[number]=fac
    return dic

if __name__=="__main__":
    k = factorials(5)
    print(k[3])

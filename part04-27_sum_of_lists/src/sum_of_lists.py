# Write your solution here
def list_sum(a:list,b:list):
    list=[]
    i=0
    while i<len(a):
        c= a[i]+b[i]
        list.append(c)
        i+=1
    return list
if __name__=="__main__":
    a= [1, 2, 3]
    b= [7, 8, 9]
    print(list_sum(a,b))
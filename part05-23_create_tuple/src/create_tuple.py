# Write your solution here
def create_tuple(x: int, y: int, z: int):
    list=[]
    a=min(x,y,z)
    list.append(a)
    b=max(x,y,z)
    list.append(b)
    c=x+y+z
    list.append(c)
    new= tuple(list)
    return new
if __name__=="__main__":
    print(create_tuple(5, 3, -1))

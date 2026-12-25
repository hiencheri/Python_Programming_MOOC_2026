# Write your solution here
def new_person(name: str, age: int):
    if name=="" or len(name)>=40 or name.find(" ")==-1 or age<0 or age>150:
        raise ValueError("Something went wrong")
    else:
        person=(name,age)
        return person
if __name__== "__main__":
    x=new_person("thu hien", -3)
    print(x)
    

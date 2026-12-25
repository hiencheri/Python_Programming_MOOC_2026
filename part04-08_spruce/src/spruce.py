# Write your solution here

def spruce(number):
    print("a spruce!")
    i=1
    a=0
    space=(number-1)*(" ")
    while i<=number:
        print(space+((a+1)*("*")))
        i+=1
        a+=2
        space=space[1:]
    print((number-1)*(" ")+"*")
# You can test your function by calling it within the following block
if __name__ == "__main__":
    spruce(5)
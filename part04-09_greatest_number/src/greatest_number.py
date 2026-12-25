# Write your solution here
def greatest_number(a,b,c):
    if a<=b:
        if b<=c:
            return c
        else:
            return b
    else:
        if a<=c:
            return c
        else:
            return a
        
        
# You can test your function by calling it within the following block
if __name__ == "__main__":
    greatest = greatest_number(10, 10, 10)
    print(greatest)
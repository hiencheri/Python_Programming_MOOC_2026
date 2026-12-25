# Copy here code of line function from previous exercise
def line(number,text):
    if text!="":
        print(text[0]*number)
    else:
        print("*"*number)

def square(size, character):
    i=1
    while i<=size:
        line(size, character)
        i+=1

    # You should call function line here with proper parameters
    

# You can test your function by calling it within the following block
if __name__ == "__main__":
    square(4, "x")
# Copy here code of line function from previous exercise
def line(number,text):
    if text!="":
        print(text[0]*number)
    else:
        print("*"*number)

def box_of_hashes(height):
    while height>0:
        line(10,"#")
        height-=1
    # You should call function line here with proper parameters

# You can test your function by calling it within the following block
if __name__ == "__main__":
    box_of_hashes(3)

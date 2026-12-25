# Copy here code of line function from previous exercise and use it in your solution
def line(number,text):
    if text!="":
        print(text[0]*number)
    else:
        print("*"*number)
def shape(size_tri,text_tri,size_rec,text_rec):
    i=1
    while i<=size_tri:
        line(i,text_tri)
        i+=1
    j=1
    while j<=size_rec:
        line(i-1,text_rec)
        j+=1

# You can test your function by calling it within the following block
if __name__ == "__main__":
    shape(5, "x", 2, "o")
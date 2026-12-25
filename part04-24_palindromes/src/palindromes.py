# Write your solution here
def palindromes(string:str):
    i=0
    list=[]
    while i< (len(string)//2):
        if string[i] ==string[len(string)-1-i]:
            i+=1
        else:
            return False
    return True
while True:
    string=input("Please type in a palindrome: ")
    if palindromes(string):
        break
    else:
        print(f"that wasn't a palindrome")
print(f"{string} is a palindrome!")


# Note, that at this time the main program should not be written inside
# if __name__ == "__main__":
# block!

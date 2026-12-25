# Write your solution here
def generate_password(length:int): 
    from string import ascii_lowercase
    from random import shuffle
    password=ascii_lowercase
    chars=[]
    for char in password:
        chars.append(char)
    shuffle(chars)
    word=chars[0:length]
    result=""
    for letter in word:
        result+=letter        
    return result
if __name__ == "__main__":
    for i in range(10):
        print(generate_password(8))

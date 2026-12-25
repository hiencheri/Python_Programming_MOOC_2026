# Write your solution here
def read_input(string, number1, number2):   
    while True:        
        try:
            item=input("Please type in a number: ")
            value=int(item)
            if value>=number1 and value<= number2:
                return value
        except ValueError:
            pass
        print(f"You must type in an integer between {number1} and {number2}")
if __name__ == "__main__":
    number = read_input("Please type in a number: ",5, 10)
    print("You typed in:", number)




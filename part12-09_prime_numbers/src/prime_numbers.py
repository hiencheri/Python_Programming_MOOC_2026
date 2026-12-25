# Write your solution here
def prime_numbers():
    number=2
    yield number
    number+=1    
    while True:
        flag =True
        for i in range(2, number):
            if number%i==0:
                flag=False
        if flag:
            yield number
        number+=1

if __name__ =="__main__":
    numbers = prime_numbers()
    for i in range(8):
        print(next(numbers))
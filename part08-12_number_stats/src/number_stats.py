# Write your solution here!
class  NumberStats:
    def __init__(self):
        self.numbers = 0
        self.count=0
        self.sum=0
        self.mean=0

    def add_number(self, number:int):
        self.count+=1
        self.sum+=number

    def count_numbers(self):
        return self.count

    def get_sum(self):
        return self.sum
    def average(self):
        try:
            mean=self.sum/self.count
        except:
            mean=0
        return mean
Stats=NumberStats()
even=NumberStats()
odd=NumberStats()
while True:
    num=int(input("Please type in integer numbers: "))
    if num==-1:
        break
    Stats.add_number(num)
    if num%2==0:
        even.add_number(num)
    else:
        odd.add_number(num)    
print(f"Sum of numbers: {Stats.get_sum()}")
print(f"Mean of numbers: {Stats.average()}")
print(f"Sum of even numbers: {even.get_sum()}")
print(f"Sum of odd numbers: {odd.get_sum()}")






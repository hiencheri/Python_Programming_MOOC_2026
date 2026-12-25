# WRITE YOUR SOLUTION HERE:
class SimpleDate:
    def __init__(self, day: int, month:int, year: int):
        self.day=day
        self.month=month
        self.year=year
    def value(self):
        return self.year*12*30 + self.month*30+self.day
    def set_value(self, day):
        self.year=day//360
        self.month=(day-self.year*360)//30
        self.day=day-self.year*360-self.month*30

    def __eq__(self, another: "SimpleDate"):
        return self.value() ==another.value()
    def __ne__(self, another):
        return self.value() != another.value()
    def __lt__(self, another):
        return self.value() < another.value()
    def __gt__(self, another):
        return self.value() > another.value()
    def __str__(self):
        return f"{self.day}.{self.month}.{self.year}"
    def __add__(self, another):
        new_day=SimpleDate(0,0,0)
        new_day.set_value(self.value()+ another)
        return new_day
    def __sub__(self, other):
        return abs(self.value()-other.value())
        
    

if __name__ == "__main__":
    d1 = SimpleDate(4, 10, 2020)
    d2 = SimpleDate(2, 11, 2020)
    d3 = SimpleDate(28, 12, 1985)

    print(d2-d1)
    print(d1-d2)
    print(d1-d3)

# Write your solution here
def hypotenuse(leg1: float, leg2: float):
    from math import sqrt
    hypo=sqrt((leg1**2)+(leg2**2))
    return hypo
if __name__ == "__main__":
    print(hypotenuse(3,4))
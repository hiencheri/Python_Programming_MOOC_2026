# Write your solution here

def roll(die: str):
    from random import choice
    die_a=[3, 3, 3, 3, 3, 6]
    die_b=[2, 2, 2, 5, 5, 5]
    die_c=[1, 4, 4, 4, 4, 4]
    if die=="A":
        result=choice(die_a)
    elif die=="B":
        result=choice(die_b)
    else:
        result=choice(die_c)
    return result
def play(die1: str, die2: str, times: int):
    won1=0
    won2=0
    tie=0
    for i in range(times):
        num1=roll(die1)
        num2=roll(die2)
        if num1>num2:
            won1+=1
        elif num1<num2:
            won2+=1
        else:
            tie+=1
    return (won1,won2,tie)

if __name__ == "__main__":
    for i in range(20):
        print(roll("A"), " ", end="")
    print()
    for i in range(20):
        print(roll("B"), " ", end="")
    print()
    for i in range(20):
        print(roll("C"), " ", end="")
    print()
    result = play("A", "C", 1000)
    print(result)
    result = play("B", "B", 1000)
    print(result)
    


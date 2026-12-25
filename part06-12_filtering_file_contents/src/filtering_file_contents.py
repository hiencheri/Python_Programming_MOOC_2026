# Write your solution here
import math
def filter_solutions():
    with (open("solutions.csv") as file,
         open("correct.csv","w") as correct_file,
         open("incorrect.csv","w") as incorrect_file):
        for line in file:
            parts=line.strip().split(";")
            if "+" in parts[1]:
                numbers=parts[1].split("+")
                result=int(numbers[0])+int(numbers[1])
            else:
                numbers=parts[1].split("-")
                result=int(numbers[0])-int(numbers[1])
            if result==int(parts[2]):                
                correct_file.write(line)
            else:
                incorrect_file.write(line)
if __name__ == "__main__":
    filter_solutions()



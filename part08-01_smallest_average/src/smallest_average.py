# Write your solution here
def smallest_average(person1: dict, person2: dict, person3: dict):
    persons=[person1,person2, person3]
    smallest={}
    min=0
    for person in persons:
        list_number=[]
        for value in person.values():
            list_number.append(value)
        list_number=list_number[1:]
        mean=sum(list_number)/len(list_number)
        if mean<min or min==0:
            min=mean
            smallest=person
    return smallest
   
if __name__ == "__main__":
    person1 = {"name": "Mary", "result1": 2, "result2": 3, "result3": 3}
    person2 = {"name": "Gary", "result1": 5, "result2": 1, "result3": 8}
    person3 = {"name": "Larry", "result1": 3, "result2": 1, "result3": 1}

    print(smallest_average(person1, person2, person3))


# Write your solution here
import json
def print_persons(filename: str): 
    with open(filename) as file:
        data=file.read()
        persons=json.loads(data)
        for person in persons:
            name=person["name"]
            age=person["age"]
            hobbies=person["hobbies"]
            hob_str=""
            for hobby in hobbies:
                hob_str += hobby+", "
            hob_str=hob_str[:-2]
            line=f"{name} {age} years ({hob_str})"
            print(line)
if __name__ =="__main__":
    print_persons("file1.json")

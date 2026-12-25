# write your solution here
def read_fruits():
    with open("fruits.csv") as new_file:
        dic={}
        for line in new_file:
            line=line.replace("\n","")
            parts=line.split(";")
            key=parts[0]
            value=float(parts[1])
            dic[key]=value
        return dic
if __name__=="__main__":
    print(read_fruits())

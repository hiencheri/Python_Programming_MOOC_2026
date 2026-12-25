def search(filename):
    search_term=input("Search term: ")
    result=[]
    with open(filename) as file:
        for line in file:
            parts=line.strip().split(" - ")
            if search_term in parts[0] or search_term in parts[1]:
                result.append(line.strip())
    for item in result:
        print(item)
if __name__ =="__main__":
    search("dictionary copy.txt")
# Write your solution here
def read_file(filename: str):
    with open(filename) as file:
        dic={}
        recipe=[]
        for line in file:
            row=line.strip()
            if line!="\n":
                recipe.append(row)
            else:
                dic[recipe[0]]=[int(recipe[1]),recipe[2:]]
                recipe=[]
        dic[recipe[0]]=[int(recipe[1]),recipe[2:]]
        return dic
def search_by_name(filename: str, word: str):
    diction=read_file(filename)
    name_list=[]
    for key in diction:
        if word.lower() in key.lower():
            name_list.append(key)
    return name_list
def search_by_time(filename: str, prep_time: int):
    dic_time=read_file(filename)
    list_time=[]
    for key,value in dic_time.items():
        if value[0]<= prep_time:
            item=f"{key}, preparation time {value[0]} min"
            list_time.append(item)
    return list_time
def search_by_ingredient(filename: str,ingredient:str):
    dic_gre=read_file(filename)
    list_gre=[]
    for key,value in dic_gre.items():
        if ingredient in value[1]:
            string=f"{key}, preparation time {value[0]} min"
            list_gre.append(string)
    return list_gre


if __name__=="__main__":
    read=read_file("recipes1.txt")
    print(read)
    found_recipes = search_by_ingredient("recipes1.txt", "eggs")
    for recipe in found_recipes:
        print(recipe)


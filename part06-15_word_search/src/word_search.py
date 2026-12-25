def find_words(search_term: str):
    with open("words.txt") as file:
        list=[]
        for line in file:
            parts=line.strip()
            if search_term[0]=="*":
                if parts.endswith(search_term[1:]):
                    list.append(parts)
            elif search_term[-1]=="*":
                if parts.startswith(search_term[:-1]):
                    list.append(parts)
            elif "." in search_term:
                if len(parts)==len(search_term):
                    for i in range(0,len(search_term)):
                        letter=True
                        if search_term[i]==".":
                            pass
                        elif parts[i] != search_term[i]:
                            letter=False 
                            break                                                                                
                    if letter==True:
                        list.append(parts)
            else:
                if parts==search_term:
                    list.append(parts)
    return list
if __name__ == "__main__":
    print(find_words("a.h"))

                



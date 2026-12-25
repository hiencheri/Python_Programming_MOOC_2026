# Write your solution here
def is_it_valid(pic: str):
    from datetime import datetime
    day=pic[0:2]
    month=pic[2:4]
    year=pic[4:6]
    marker=pic[6]
    check=True
    if len(pic)==11:
        check=True
    else:
        check=False
        return False
    if marker=="+":
        ful_year=1800+int(year)
        check=True
    elif marker=="-":
        ful_year=1900+int(year)
        check=True
    elif marker=="A":
        ful_year=2000+int(year)
        check=True
    else:
        check=False
        return False
    date=f"{day}/{month}/{ful_year}"
    try:
        if datetime.strptime(date,"%d/%m/%Y"):
            check=True
    except ValueError:
        check=False
        return False
    person_iden=pic[7:10]
    con_char=pic[-1]
    check_str="0123456789ABCDEFHJKLMNPRSTUVWXY"
    num=int(pic[0:6]+person_iden)
    index=num%31
    if check_str[index]==con_char:
        check=True
    else:
        check=False
        return False
    if check ==True:
        return True
if __name__== "__main__":
    pic=is_it_valid("310823A9877")
    print(pic)



    

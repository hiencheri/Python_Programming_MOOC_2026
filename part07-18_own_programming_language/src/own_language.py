# Write your solution here
from string import ascii_uppercase, ascii_lowercase, ascii_letters, digits
import operator
def mov(a,b,dic_var):
    if b.isdigit():
        dic_var[a]=int(b)
    else:
        dic_var[a]=dic_var[b]
    return dic_var[a]
def add(a,b,dic_var):
    if b.isdigit():
        dic_var[a]+=int(b)
    else:
        dic_var[a]+=dic_var[b]
    return dic_var[a]
def sub(a,b,dic_var):
    if b.isdigit():
        dic_var[a]-=int(b)
    else:
        dic_var[a]-=dic_var[b]
    return dic_var[a]
def mul(a,b,dic_var):
    if b.isdigit():
        dic_var[a]*=int(b)
    else:
        dic_var[a]*=dic_var[b]
    return dic_var[a]
def run(program: list):
    dic_var={}
    for letter in ascii_uppercase:
        dic_var[letter]=0  
    dic_op={">=": operator.ge, ">":operator.gt,"<=":operator.le,"<":operator.lt,"==":operator.eq,"!=":operator.ne}
    dic_loca={}    
    for i in range(0,len(program)):
        if ":" not in program[i]:
            continue
        else:
            key=program[i][:-1]
            dic_loca[key]=i
    result=[]
    i=0
    while i < len(program):
        if program[i] =="END":
            break
        else:
            if " " in program[i]:
                parts=program[i].split(" ")
                key=parts[1]
                if parts[0] =="MOV":
                    mov(key,parts[2],dic_var)
                elif parts[0] =="PRINT":
                    if parts[1].isdigit():
                        result.append(int(parts[1]))
                    else:
                        result.append(dic_var[key])
                elif parts[0] == "ADD":
                    add(key,parts[2],dic_var)
                elif parts[0] == "SUB":
                    sub(key,parts[2],dic_var)
                elif parts[0] == "MUL":
                    mul(key,parts[2],dic_var)
                elif parts[0] == "JUMP":
                    i=dic_loca[parts[1]]
                elif parts[0] =="IF":                    
                    a=dic_var[parts[1]]
                    if parts[3].isdigit():
                        b=int(parts[3])
                    else:
                        b=dic_var[parts[3]]
                    if dic_op[parts[2]](a,b):
                        i=dic_loca[parts[-1]]
                    else:
                        pass
            else:
                pass           
        i+=1
    return result
if __name__ =="__main__":       
    program4 = []
    program4.append("MOV A 10")
    program4.append("start:")
    program4.append("PRINT A")
    program4.append("SUB A 1")
    program4.append("IF A > 0 JUMP start")
    program4.append("END")  
    result = run(program4) 
    print(result)








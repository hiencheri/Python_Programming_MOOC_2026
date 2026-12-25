# Write your solution here
def anagrams(text1,text2):
    if sorted(text1)==sorted(text2):
        return True
    else:
        return False
if __name__=="__main__":
    print(anagrams("tame", "meta")) 
    print(anagrams("tame", "mate")) 
    print(anagrams("tame", "team")) 
    print(anagrams("tabby", "batty"))
    print(anagrams("python", "java")) 
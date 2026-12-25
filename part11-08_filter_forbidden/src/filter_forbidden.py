# WRITE YOUR SOLUTION HERE:
def filter_forbidden(string: str, forbidden: str):
    result= "".join([char for char in string if char not in forbidden])
    return result
if __name__ =="__main__":
    sentence = "Once! upon, a time: there was a python!??!?!"
    filtered = filter_forbidden(sentence, "!?:,.")
    print(filtered)
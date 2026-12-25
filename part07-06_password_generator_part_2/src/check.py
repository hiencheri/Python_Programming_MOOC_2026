from string import ascii_lowercase
from string import punctuation
pool=ascii_lowercase
for i in range(10):
    pool+=str(i)    
pool+=punctuation
print(pool)
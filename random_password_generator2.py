import random
import string
password=[]
for k in range (0,8):
    password.append(random.choice(string.printable))
str="".join(password)
print(str)
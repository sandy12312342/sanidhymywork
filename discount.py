import random
special_c=["@","#","$","%","&","!","*"]
alpha_small=[chr(i) for i in range (65,91)]
alpha_big=[chr(j) for j in range (97,123)]
password=[]
for k in range (0,8):
    n=random.choice([1,2,3])
    match n:
        case 1:
            password.append(random.choice(special_c))
        case 2:
             password.append(random.choice(alpha_small))
        case 3:
            password.append(random.choice(alpha_big))
str=""
for l in range(0,len(password)):
    str=str+password[l]
print("your password is : \n",str)
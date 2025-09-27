import random
ans="y"
while(ans=="y"):

    user={1:"stone",2:"paper",3:"scissor"}
    n2=list(user.keys())
    n3=list(user.items())
    n=random.choice(n2)
    n1=1
    for i in range(0,3):
        print(n3[i][0],".",n3[i][1])
    n1=int(input("enter a choice(number)"))
    if(n1==n):
        print("its a draw")
    elif(n1==1 and n==2):
        print("computer wins")
    elif(n1==1 and n==3):
        print("you win")
    elif(n1==2 and n==1):
        print("you win")
    elif(n1==2 and n==3):
        print("computer wins")
    elif(n1==3 and n==1):
        print("computer wins")
    elif(n1==3 and n==2):
        print("you win")
    ans=input("do you want to countinue?(y/n)")



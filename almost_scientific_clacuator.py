from re import match
from sympy import diff,Symbol
import sys
import math
ans="y"
while(ans=="y"):
    op=["+","-","*","^","/","%","differentiation","exit"]
    n2=1
    for i in range(0,len(op)):
    
            print(n2,".",op[i])
            n2+=1
    sign=int(input("enter a choice (number)"))
    if (sign!=7):
         n=int(input("enter a number"))
         n1=int(input("input another number"))
      
    add=1
    match sign:
            case 1:
                add=n+n1
            case 2:
                add=n-n1
            case 3:
                add=n*n1
            case 5:
                add=n/n1
            case 6:
                add=n%n1
            case 4:
                add=math.pow(n,n1)
            case 8:
                exit()
            case 7:
              f=input("enter a function")
              x=Symbol('x')
              df=diff(f,x)
              print(df)
    if (sign!=7):
        print("the ans is",add)
    ans=input("do you wat to countinue??(y/n)")
    
        

    

from sympy import diff,Symbol
x=Symbol('x')
f=input("enter a function : \n")
for i in range(0,10):
    df=diff(f,x)
    print((df))
    f=df
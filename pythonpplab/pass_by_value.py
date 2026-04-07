def modify(x):
    print("Inside function, x =", x)
    x += 10
    print("Inside function after modification, x =", x)
x=int(input("Enter a number: "))
print("Before function call, x =", x)
modify(x)
print("After function call, x =", x)
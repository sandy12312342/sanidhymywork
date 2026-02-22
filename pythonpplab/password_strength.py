n = input("enter a string: ")

if (len(n) == 8 and
    any(c.isupper() for c in n) and
    any(c.islower() for c in n) and
    any(c.isdigit() for c in n)):
    print("password is strong")
else:
    print("password is weak")
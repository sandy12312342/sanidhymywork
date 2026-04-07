count = 0
def rev(n):
    global count
    count+=1
    if n < 10:
        return n
    else:
        print(n)
        return (n % 10) * 10 ** (len(str(n)) - 1) + rev(n // 10)
n = int(input("Enter a number: "))
print("Reversed number:", rev(n))
print("Count:", count)

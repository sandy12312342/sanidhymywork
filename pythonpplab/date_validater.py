d = int(input("Day: "))
m = int(input("Month: "))
y = int(input("Year: "))
# days in each month
month_days = [31, 29 if ((y%400==0) or (y%4==0 and y%100!=0)) else 28,
 31,30,31,30,31,31,30,31,30,31]
if m < 1 or m > 12:
    print("Invalid date")
elif d < 1 or d > month_days[m-1]:
    print("Invalid date")
else:
    d += 1
    if d > month_days[m-1]:
        d = 1
        m += 1
        if m > 12:
            m = 1
            y += 1
    print("Next Date is:", d, "/", m, "/", y)
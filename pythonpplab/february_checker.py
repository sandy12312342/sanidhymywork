

year = int(input("Enter a year: "))
flag=0
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
  print("this is a leap year")
  flag=1
else:
  print("this is not a leap year")

if year % 100 == 0:
    print(f"{year} is a century year.")
else:
    print(f"{year} is not a century year.")
if flag==1:
  print("february has 29 days")
else:
  print("february has 28 days")

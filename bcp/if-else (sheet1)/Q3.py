#  Divisible by 3 and last digit is 4
n = int(input("enter value of n "))
if n % 3 == 0 and n % 10 == 4:
    print("yes")
else:
    print("no")
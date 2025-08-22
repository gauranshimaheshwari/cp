#  Divisible by 7 or last digit is 5

n = int(input("enter value of n "))
if n % 7 == 0 or n % 10 == 5:
    print("yes")
else:
    print("no")
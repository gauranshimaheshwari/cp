# to calculate and print the sum of the digits of the given number n

n = int(input("enter value of n: "))
total = 0
temp = n
while temp > 0:
    total += temp % 10
    temp //= 10
print("Sum of digits =", total)



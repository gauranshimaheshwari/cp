# print the count of digits of that number.

n = int(input("enter value of n"))
count = 0
temp = n
while temp > 0:
    count += 1
    temp //= 10
print("Number of digits =", count)

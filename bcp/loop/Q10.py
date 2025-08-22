#  Check if a number is a palindrome
a = int(input("enter a "))
reverse = 0
temp = a
while temp > 0:
    reverse = reverse * 10 + temp % 10
    temp //= 10
if a == reverse:
    print("Yes")
else:
    print("No")
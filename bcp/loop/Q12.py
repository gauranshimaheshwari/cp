# Calculate A^B
A = int(input("Enter A: "))
B = int(input("Enter B: "))
result = 1
for i in range(B):
    result *= A
print(f"{A}^{B} =", result)
# minimum element  among given number

A = int(input("enter number A: "))
B = int(input("enter number B: "))
C = int(input("enter number C: "))

if A <= B and A <= C:
    print("Minimum:", A)
elif B <= A and B <= C:
    print("Minimum:", B)
else:
    print("Minimum:", C)

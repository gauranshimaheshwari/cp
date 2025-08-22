#  Type of triangle based on angles
a = int(input("enter angle a"))
b = int(input("enter angle b"))
c = int(input("enter angle c"))
if a + b + c == 180:
    if 90 in (a, b, c):
        print("Right Triangle")
    elif max(a, b, c) > 90:
        print("Obtuse Triangle")
    else:
        print("Acute Triangle")
else:
    print("Invalid Triangle")
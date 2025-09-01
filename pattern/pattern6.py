n = int(input("enter value of n "))
for i in range(n, 0, -1):   
    print("*", end="")      
    if i > 1:               
        print(" "*(2*i-3), end="")  
        print("*")         
    else:
        print()             

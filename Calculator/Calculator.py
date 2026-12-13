while(True):
    print('''Choose the operation 
1. Addition 
2. Subtraction
3. Multiplication
4. Division 
5. Power
6. Exit''')
    n = int(input("Enter the number:"))
    if(n==1):
        a = int(input("Enter the 1st num:"))
        b = int(input("Enter the 2nd num:"))
        print(f"Answer is {a+b}")
    elif(n==2):
        a = int(input("Enter the 1st num:"))
        b = int(input("Enter the 2nd num:"))
        print(f"Answer is {a-b}")
    elif(n==3):
        a = int(input("Enter the 1st num:"))
        b = int(input("Enter the 2nd num:"))
        print(f"Answer is {a*b}")
    elif(n==4):
        a = int(input("Enter the 1st num:"))
        b = int(input("Enter the 2nd num:"))
        if(b!=0):
            print(f"Answer is {a/b}")
        else:
            print("Not possible")
    elif(n==5):
        a = int(input("Enter the 1st num:"))
        b = int(input("Enter the 2nd num:"))
        print(f"Answer is {a**b}")
    elif(n==6):
        break
    else:
        print("Invalid choice")
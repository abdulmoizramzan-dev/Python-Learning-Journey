FILE = "atm.txt"

def assign():
    try:
        with open(FILE, "r") as f:
            lines = f.read().split("\n")
            return int(lines[0]), int(lines[1])
    except (ValueError, FileNotFoundError, IndexError):
        return 10000, 6967

def save(bal, p):
    with open(FILE, "w") as f:
        f.write(str(bal) + "\n" + str(p))

balance, pin = assign()

print("---ATM---")
while True:
    u = int(input("Enter PIN: "))

    if u != pin:
        print("Wrong PIN!")
        continue                      

    while True:                       
        print('''
1. Check Balance
2. Deposit
3. Withdraw
4. Change PIN
5. Exit
''')
        choice = input("Choose: ")

        if choice == "1":
            print("---ATM---")
            print(f"Your balance is {balance} rupees")

        elif choice == "2":
            print("---ATM---")
            dep = int(input("Enter the amount to deposit: "))
            balance += dep
            save(balance, pin)

        elif choice == "3":
            print("---ATM---")
            wit = int(input("Enter the withdrawal amount: "))
            if wit <= balance:
                balance -= wit        
                save(balance, pin)
                print(f"{wit} withdrawn")
            else:
                print("Insufficient balance")

        elif choice == "4":
            print("---ATM---")
            old = int(input("Enter current PIN: "))
            if old == pin:
                pin = int(input("Enter a new PIN: "))  
                save(balance, pin)
                print("PIN changed")
            else:
                print("Wrong PIN!")

        elif choice == "5":
            print("Goodbye") 
            break                  

        else:
            print("Invalid choice")

    break                             
name = ["Josh","Harry","Moiz"] # names holder
email_phone = {"02188448":"josh@gmail.com","88548392":"harry@gmail.com","858673":"moiz@gmail.com"} # info holder
while(True): # options
    print('''1. Add
2. Search
3. Update
4. Delete
5. Display All
6. Exit''')

    n = input("Enter a number:")

    if n == "1":
        N = input("Enter a name: ")
        name.append(N)
        p = input("Enter phone number: ")
        e = input("Enter email: ")
        email_phone[p] = e

    elif n == "2":
        Name = str(input("Enter a name:")).title()
        if Name in name:
            index = name.index(Name) # this gets us an index
            print(list(email_phone.items())[index]) # here we convert dict to list so we can get data of need 

        else:
            print("No match found")

    elif n == "3":
        Name = str(input("Enter a name:")).title()
        while(True):
            if Name in name:
                index = name.index(Name)
                try:
                    num = int(input("Enter a valid number: "))
                    email = str(input("Enter an email: "))
                    item = list(email_phone.items())
                    item[index] = (num,email)
                    email_phone = dict(item)
                    print("Task done sucefully!")
                    break


                except Exception as e:
                    print("Not valid!")
                    continue
            else:
                print("No name found!")
                break

    elif n == "4":
         Name = str(input("Enter a name:")).title()
         while(True):
            if Name in name:
                index = name.index(Name)
                del name[index]
                temp = list(email_phone.keys())[index]
                email_phone.pop(temp)
                print("Task done succefully!")
                break

            else:
                print("No name found to delete.")
                break
    elif n == "5":
        for i in name:
            index = name.index(i)
            info = list(email_phone.items())[index]
            print(f"Name:{i}    Info:{info}")




    elif n == "6":
        break

    else:
        print("Wrong choice!")

     
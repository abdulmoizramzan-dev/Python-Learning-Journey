import random as rd
import string as st

def gen(l):
    letters = st.ascii_letters + st.punctuation + st.digits
    password = ""
    for i in range(l):
        password += rd.choice(letters)

    return password




while(True):
    print('''
1.Get password
2.Exit''')
    try:
        opt = int(input("Choose option:"))
        if opt == 1:
            try:
                l = int(input("Enter length:"))
                if l > 0:
                    print(gen(l))
                else:
                    print("Length should be more than 0")
            except ValueError as e:
                print("Invalid.")
            

        elif opt == 2:
            break

        else:
            print("Choose a valid option!")

    except Exception as e:
        print("Choose a valid option!")
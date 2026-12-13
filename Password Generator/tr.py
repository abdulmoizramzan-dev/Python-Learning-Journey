import random as rd
import string as st

def gen(l):
    letters = st.ascii_letters + st.punctuation + st.digits
    password = ""
    for i in range(l):
        password += rd.choice(letters)

    print(password)

gen(9)
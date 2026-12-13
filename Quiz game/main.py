import random
user_score = []

q1 = [
    "What is the capital of Pakistan?\n1. Karachi\n2. Lahore\n3. Islamabad\n4. Quetta",

    "What is 5 + 7?\n1. 10\n2. 11\n3. 12\n4. 13",

    "Which planet is known as the Red Planet?\n1. Earth\n2. Mars\n3. Jupiter\n4. Venus",

    "What is the largest ocean?\n1. Atlantic Ocean\n2. Indian Ocean\n3. Arctic Ocean\n4. Pacific Ocean",

    "Which language is mainly used for web page structure?\n1. Python\n2. HTML\n3. SQL\n4. C++",

    "What is the square root of 64?\n1. 6\n2. 7\n3. 8\n4. 9",

    "Who wrote Romeo and Juliet?\n1. William Shakespeare\n2. Charles Dickens\n3. J.K. Rowling\n4. Mark Twain",

    "Which gas do humans need to breathe?\n1. Carbon Dioxide\n2. Oxygen\n3. Nitrogen\n4. Hydrogen",

    "What does CPU stand for?\n1. Central Processing Unit\n2. Computer Personal Unit\n3. Central Program Unit\n4. Computer Processing User",

    "Which of these is a Python data type?\n1. List\n2. Folder\n3. Keyboard\n4. Monitor",

    "What is 10 × 10?\n1. 10\n2. 50\n3. 100\n4. 1000",

    "Which country is famous for the pyramids?\n1. Pakistan\n2. Egypt\n3. China\n4. Japan",

    "Which keyword is used to create a function in Python?\n1. func\n2. function\n3. def\n4. create",

    "What does RAM stand for?\n1. Random Access Memory\n2. Read Access Memory\n3. Rapid Action Memory\n4. Random Available Memory",

    "Which symbol is used for comments in Python?\n1. //\n2. #\n3. <!-- -->\n4. **",

    "What is the national language of Pakistan?\n1. Punjabi\n2. English\n3. Urdu\n4. Sindhi",

    "Which planet is closest to the Sun?\n1. Venus\n2. Earth\n3. Mercury\n4. Mars",

    "What does HTML stand for?\n1. Hyper Text Markup Language\n2. High Text Machine Language\n3. Hyper Transfer Markup Language\n4. Home Tool Markup Language",

    "Which Python method adds an item to the end of a list?\n1. add()\n2. append()\n3. insert()\n4. push()",

    "What is 100 divided by 4?\n1. 20\n2. 25\n3. 30\n4. 40"
]


a1 = [
    3,
    3,
    2,
    4,
    2,
    3,
    1,
    2,
    1,
    1,
    3,
    2,
    3,
    1,
    2,
    3,
    3,
    1,
    2,
    2
]
# funcs folks
def Score(user_score):
    for i in range(len(user_score)):
        print(f"In round no {i+1} {user_score[i]}/20")

def Randomized_Questions(q1,a1,user_score):
    index = random.sample(range(20),20)
    s = 0
    for i in index:
        print(q1[i])
        while True:
            try:
                n = int(input("Enter a the option:"))
                if (n>0 and n<5):
                    if n == a1[i]:
                        s += 1
                        break
                    else:
                        break
                else:
                    print("There is no option like that.")
                    continue
            except Exception as e:
                print("Type a number this time! ")
    user_score.append(s)

def Final_Percentage(user_score):
    o = 0
    t = 0
    n = 0
    for i in user_score:
        o += i
        n = n+1

    t = n*20
    per = round(((o/t)*100),2)
    print(f"{per}")

while(True):
    print("--------Welcome to the Quiz game--------")
    print('''---------Chose the mode----------
    1.Score
    2.Questions
    3.Final Percentage
    4.Break''')
    try:
        n = int(input("Enter a number:"))

        if n == 1:
            Score(user_score)

        elif n == 2:
            Randomized_Questions(q1,a1,user_score)

        elif n == 3:
            Final_Percentage(user_score)

        elif n == 4:
            break


    except Exception as e:
        print("Cannot access that yet.")


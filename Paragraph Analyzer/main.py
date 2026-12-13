# funcs
def words(p):
    l = 0
    words = p.split() # this turns string into list
    for i in words:
        l += 1

    print(l)

def chars(p):
    l = 0
    lp = 0
    for i in p:
        l += 1
        if " " in i:
            lp += 0
        else:
            lp += 1

    print(f"There are {l} characters including spaces and {lp} characters excluding spaces")

def sentences(p):
    l = 0
    for i in p:
        if "." in i:
            l += 1

        elif "!" in i:
            l += 1

        elif "?" in i:
            l += 1

    print(l)

def commonW(p):
    words = p.split()
    counter = {}
    # words is a list now 
    for word in words:
        if word in counter:
            counter[word] += 1
        else:
            counter[word] = 1

    highest_count = 0
    most_common = []

    for word in counter:
        if counter[word] >= highest_count:
            highest_count = counter[word]

    for word in counter:
        if counter[word] == highest_count:
            most_common.append(word)

    print(f"Most common word/words {most_common} with {highest_count} appearances")

while True:
    p = str(input("Enter a paragraph or enter 0 to exit: ")) # take para

    if p == "0":
            break

    print('''1. Find number of words
2. Find number of characters
3. Find number of sentences
4. Common word
5. Enter a new paragraph
6. Exit''')
    

    while True:

        try:
            i = int(input("Enter a number:"))

            if i == 1:
                words(p)

            if i == 2:
                chars(p)

            if i == 3:
                sentences(p)

            if i == 4:
                commonW(p)

            if i == 5:
                break

            if i == 6:
                break

        except Exception as e:
            print("Wrong option")



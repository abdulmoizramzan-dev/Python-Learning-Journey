# arrays
student_names = []
sub_marks = {}
# function

def show_high(d): # for 4th option
    totals = {}
    for s, subject in d.items():
        t = sum(subject.values())
        totals.update({s:t})
    Max = max(totals,key=totals.get)
    return f"Top student: {Max} with {totals[Max]} marks!"

def show_sub_top(students): # for 5th option
    subject = input("Enter subject: ").capitalize()
    found = False
    for student , item in students.items():
        if subject in item.keys():
            found = True
            break
    if found == True :
        topper_name = None
        topper_marks = -1
        for student , item in students.items():
            if(item[subject]>topper_marks):
                topper_marks = item[subject]
                topper_name = student
        return f"{topper_name} is the topper of {subject} with {topper_marks}"
    else:
        return "No such subject exists or wrong spellings"



# inerface workings
while True:
    
    print("1. Add Student")
    print("2. Update Marks")
    print("3. Show All Students")
    print("4. Show Top Student")
    print("5. Show Subject Toppers")
    print("6. Exit")
    choice = input("Choose an option: \n")

    if choice == "1":
        student = input("Enter student name: \n").capitalize()
        student_names.append(student)
        sub_marks[student] = {}
        subject = input("Enter subject: \n").capitalize()
        marks = int(input("Enter marks: \n"))
        sub_marks[student][subject] = marks
        print("\nStudent Added!")

    elif choice == "2":
        student = input("Enter student name: ")
        if student in student_names:
            subject = input("Enter subject name: \n").capitalize()
            marks = int(input("Enter marks: \n"))
            sub_marks[student][subject] = marks
            print("\nMarks Updated Successfully!")
        else:
             print("There is no student with this name in record")
            
    elif choice == "3":
        print(sub_marks)  

    elif choice == "4":
        print(show_high(sub_marks))

    elif choice == "5":
        print(show_sub_top(sub_marks))

    elif choice == "6":
        break

    else :
        print("Invalid choice dumbass!")
    
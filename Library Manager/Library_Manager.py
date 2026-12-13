# arrays
book_info = {}
borrowed_books = {}

# interface of the system
while True:
    print("Options;")
    print("1.Add book")
    print("2.Show all book_info")
    print("3.Borrow book")
    print("4.Return book")
    print("5.Show borrowed books")
    print("6.Exit")
    choice = input("Choose an option: ")

# working of the system
    # for option 1
    if choice == "1":
        while True :
            book = input("Enter book name or type exit to exit: ").capitalize()
            if book == "Exit":
                break
            else:
                author = input("Enter author name: ").capitalize()
                copies = int(input("Enter number of copies: "))
                if book not in book_info:
                    book_info[book] = {}
            
            book_info[book] = {"author":author,"copies":copies}
            
    # for option 2
    elif choice == "2":
        for book , info in book_info.items():
            print(f"Book: {book}")
            print(f"    Author: {info['author']}")
            print(f"    Copies: {info['copies']}")

    # for option 3
    elif choice == "3":
        while True:
            b_name = input("Enter book name: ").title()
    
            if b_name in book_info:  # book exists
                if book_info[b_name]["copies"] > 0:  # available copies
                    dec = input("Type 'Yes' to confirm or any other word to leave: ").capitalize()
            
                    if dec == "Yes":
                        book_info[b_name]["copies"] -= 1  # reduce from library
                
                        if b_name in borrowed_books:  # already borrowed
                            borrowed_books[b_name]["copies"] += 1
                        else:  # first time borrowing this book
                            borrowed_books[b_name] = {"author": book_info[b_name]["author"], "copies": 1}
                
                        print(f"You borrowed {b_name}")
                        break
                    else:
                        break
                else:
                    print("No copies available")
            else:
                print("No book_info found!")

    # for option 4
    elif choice == "4":
        Return = input("Enter the returning book name: ").title()
        if Return in borrowed_books and borrowed_books[Return]["copies"] > 0 :
            borrowed_books[Return]["copies"] -= 1
            book_info[Return]["copies"] += 1
            print("Successfully returned :)")
        else:
            print("There is no borrowed book uunder this name")
    # for option 5 
    elif choice == "5":
        for book, info in borrowed_books.items():
            print(f"Borrowed Book: {book}")
            print(f"Number of borrowed copies: {info['copies']}\n") 

    # for opion 6
    elif choice == '6':
        break

    else:
        print("Invalid option!")


library = []
issued = []

def add_book():
    book = input("Enter book name to be added: ")
    library.append(book)
    print(f"'{book}' has been added")

def issue_book():
    book = input("Enter book name to be issued: ")
    if book in library:
        library.remove(book)
        issued.append(book)
        print(f"'{book}' has been issued")
    else:
        print(f"'{book}' is not present in the library")


def return_book():
    book = input("Enter book name to be returned: ")
    if book in issued:
        library.append(book)
        print(f"'{book}' has been returned")
        issued.remove(book)
    else:
        print("This is not the book that has been issued to you")

def view_book():
    if not library:
        print("No books are present in the library")
    else:
        print("List of books")
        idx = 1
        for book in library:
            print(f"{idx}. {book}")
            idx +=1
            
        print()

while(True):
    print("------------------------------Library Management System------------------------------")
    print("1. Add Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. View Books")
    print("5. Exit")
    
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        add_book()
    
    elif choice == 2:
        issue_book()
    
    elif choice == 3:
        return_book()
    
    elif choice ==4:
        view_book()
    
    elif choice == 5:
        print("Thank You, You are now Exiting the Library Managment System")
        break
    
    else:
        print("Invalid Choice Try again")
        print("Note: Just write the index number of the perticular operation you want to perform.")
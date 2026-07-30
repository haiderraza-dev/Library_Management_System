import json
from book import Book
books = []
def save_books():
    data = []

    for book in books:
        data.append({
            "title": book.title,
            "author": book.author,
            "book_id": book.book_id,
            "status": book.status
        })

    with open("books.json", "w") as file:
        json.dump(data, file, indent=4)

    print("Books saved successfully!") 
def load_books():
    try:
        with open("books.json", "r") as file:
            data = json.load(file)

            for item in data:
                book = Book(
                    item["title"],
                    item["author"],
                    item["book_id"]
                )

                book.status = item["status"]

                books.append(book)

        print("Books loaded successfully!")

    except FileNotFoundError:
        print("No previous books found!")       
def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")

    if title.strip() == "":
        print("Book title cannot be empty!")
        return

    if author.strip() == "":
        print("Author name cannot be empty!")
        return

    try:
        book_id = int(input("Enter book ID: "))
    except ValueError:
        print("Please enter a valid Book ID!")
        return

    for book in books:
        if book.book_id == book_id:
            print("Book ID already exists!")
            return

    book = Book(title, author, book_id)
    books.append(book)
    save_books()

    print("Book added successfully!")
def view_books():
    if len(books) == 0:
        print("No books found!")
    else:
        for book in books:
            book.display()
            print("-" * 35)
def search_book():
    if len(books) == 0:
        print("No books found!")
        return

    try:
        book_id = int(input("Enter book ID to search: "))
    except ValueError:
        print("Please enter a valid Book ID!")
        return

    found = False

    for book in books:
        if book.book_id == book_id:
            book.display()
            print("-" * 35)
            found = True
            break

    if not found:
        print("Book not found!")  
def issue_book():
    if len(books) == 0:
        print("No books found!")
        return

    try:
        book_id = int(input("Enter book ID to issue: "))
    except ValueError:
        print("Please enter a valid Book ID!")
        return

    for book in books:
        if book.book_id == book_id:

            if book.status == "Available":
                book.status = "Issued"
                save_books()
                print("Book issued successfully!")
            else:
                print("This book is already issued!")

            return

    print("Book not found!")    
def return_book():
    if len(books) == 0:
        print("No books found!")
        return

    try:
        book_id = int(input("Enter book ID to return: "))
    except ValueError:
        print("Please enter a valid Book ID!")
        return

    for book in books:
        if book.book_id == book_id:

            if book.status == "Issued":
                book.status = "Available"
                save_books()
                print("Book returned successfully!")
            else:
                print("This book is already available!")

            return

    print("Book not found!")  
def delete_book():
    if len(books) == 0:
        print("No books found!")
        return

    for index, book in enumerate(books):
        print(index + 1, "-", book.title, "-", book.book_id)

    try:
        choice = int(input("Enter book number to delete: "))
    except ValueError:
        print("Please enter a valid number!")
        return

    if choice >= 1 and choice <= len(books):
        removed_book = books.pop(choice - 1)
        save_books()
        print(f"{removed_book.title} deleted successfully!")
    else:
        print("Invalid book number!")  
 
load_books() #calling function                  
while True:
    print("\n========== Library Management System =========")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        search_book()
    elif choice == "4":  
        issue_book()
    elif choice == "5": 
        return_book()
    elif choice == "6":   
        delete_book()
    elif choice == "7":          
        print("Program Ended.")
        break
    else:
        print("Invalid Choice!")                   
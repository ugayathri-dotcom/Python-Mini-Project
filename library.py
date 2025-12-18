 #Library Management System

books = {
    "Python Basics": {"author": "John", "copies": 3},
    "Data Science": {"author": "Alice", "copies": 2},
    
}

borrowed_books = {}

def library():
    while True:
        print("\n--- Library Menu ---")
        print("1. View Books")
        print("2. Add Book")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Search Books")
        print("6. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            print("\nAvailable Books:")
            for book, info in books.items():
                print(f"{book} by {info['author']} - Copies: {info['copies']}")
        
        elif choice == "2":
            book = input("Enter book name: ")
            author = input("Enter author name: ")
            copies = int(input("Enter number of copies: "))
            books[book] = {"author": author, "copies": copies}
            print("Book added successfully!")
        
        elif choice == "3":
            book = input("Enter book name to borrow: ")
            if book in books and books[book]["copies"] > 0:
                books[book]["copies"] -= 1
                borrowed_books[book] = borrowed_books.get(book, 0) + 1
                print("Book borrowed successfully!")
            else:
                print("Book not available!")
        
        elif choice == "4":
            book = input("Enter book name to return: ")
            if book in borrowed_books and borrowed_books[book] > 0:
                books[book]["copies"] += 1
                borrowed_books[book] -= 1
                print("Book returned successfully!")
            else:
                print("You did not borrow this book!")
        elif choice=="5":
            book=input("Enter book title")
            if book in books or book in borrowed_books:
                print(f"The searched book is available")
            else:
                print("Book not found")
        
        elif choice == "6":
            print("Exiting library system. Goodbye!")
            break
        
        else:
            print("Invalid choice!")

library()
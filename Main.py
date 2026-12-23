class Book:
    def __init__(self, title, author, available=True):
        self.title = title
        self.author = author
        self.available = True if available is None else available

class Library:
    def __init__(self, books=[]):
        self.books = [] if books is None else books

    def borrow_book(self, title, author): # take from collection/library
        for book in self.books:
            if book.title == book.title and book.author == book.author:
                print(f"Book '{book.title}' by {book.author} already in collection.")
                return
        new_book = Book(title, author, available=False)
        self.books.append(new_book)
        print(f"You have borrowed '{title}' by {author}.")


    def return_book(self, title, author): # return to collection/library
        for book in self.books:
            if book.title == title and book.author == author:
                self.books.remove(book)
                book.available = True
                print(f"Book '{book.title}' by {book.author} returned.")
                return
        print(f"Book '{title}' by {author} not in collection.")

    def catalog_display(self): # display all books in the library
        print("Library Catalog:")
        for book in self.books:
            status = "Available" if book.available else "Not Available"
            print(f"Title: {book.title}, Author: {book.author}, Status: {status}")
        if not self.books:
            print("Empty: No books selected yet.")

if __name__ == "__main__":
    print("Welcome to the Library Management System!")
    library = Library()
    while True:
        choice = input("""Options:
              1. borrow book
              2. return book
              3. display catalog
              4. Exit
        """)
        if choice == "1":
            title = input("Enter the title of the book you want to borrow: ")
            author = input("Enter the author of the book: ")
            library.borrow_book(title, author)
        
        elif choice == "2":
            title = input("Enter the title of the book you want to return: ")
            author = input("Enter the author of the book: ")
            library.return_book(title, author)
        elif choice == "3":
            library.catalog_display()
        elif choice == "4":
            print("Exiting...")
            exit()
        else: 
            print("Invalid choice. Please try again.")
            continue

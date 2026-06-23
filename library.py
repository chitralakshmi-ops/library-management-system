import json

class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_checked_out = False

def list_books(library):
    for book in library:
        status = "Checked out" if book.is_checked_out else "Available"
        print(f"{book.title} by {book.author} - {status}")

def add_book(library, title, author, isbn):
    new_book = Book(title, author, isbn)
    library.append(new_book)
    print(f"Added: {title}")

def search_book(library, title):
    for book in library:
        if book.title.lower() == title.lower():
            return book
    return None

def checkout_book(library, title):
    book = search_book(library, title)
    if book is None:
        print("Book not found.")
    elif book.is_checked_out:
        print(f"'{book.title}' is already checked out.")
    else:
        book.is_checked_out = True
        print(f"You checked out '{book.title}'.")

def return_book(library, title):
    book = search_book(library, title)
    if book is None:
        print("Book not found.")
    elif not book.is_checked_out:
        print(f"'{book.title}' was not checked out.")
    else:
        book.is_checked_out = False
        print(f"You returned '{book.title}'.")

def save_library(library, filename="library.json"):
    data = []
    for book in library:
        data.append({
            "title": book.title,
            "author": book.author,
            "isbn": book.isbn,
            "is_checked_out": book.is_checked_out
        })
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)
    print("Library saved.")

def load_library(filename="library.json"):
    try:
        with open(filename, "r") as f:
            data = json.load(f)
    except FileNotFoundError:
        return []
    library = []
    for item in data:
        book = Book(item["title"], item["author"], item["isbn"])
        book.is_checked_out = item["is_checked_out"]
        library.append(book)
    return library

def main():
    library = load_library()
    
    while True:
        print("\n--- Library Menu ---")
        print("1. List all books")
        print("2. Add a book")
        print("3. Search for a book")
        print("4. Check out a book")
        print("5. Return a book")
        print("6. Save and quit")

        choice = input("\nEnter your choice (1-6): ")

        if choice == "1":
            list_books(library)

        elif choice == "2":
            title = input("Title: ")
            author = input("Author: ")
            isbn = input("ISBN: ")
            add_book(library, title, author, isbn)

        elif choice == "3":
            title = input("Enter title to search: ")
            found = search_book(library, title)
            if found:
                status = "Checked out" if found.is_checked_out else "Available"
                print(f"Found: {found.title} by {found.author} - {status}")
            else:
                print("Book not found.")

        elif choice == "4":
            title = input("Enter title to check out: ")
            checkout_book(library, title)

        elif choice == "5":
            title = input("Enter title to return: ")
            return_book(library, title)

        elif choice == "6":
            save_library(library)
            print("Goodbye!")
            break

        else:
            print("Invalid choice, please enter a number 1-6.")

if __name__ == "__main__":
    main()
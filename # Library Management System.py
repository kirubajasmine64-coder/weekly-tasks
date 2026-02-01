# Library Management System

library = {}

def add_book(book_id, book_name):
    library[book_id] = {"name": book_name, "issued": False}

def issue_book(book_id):
    if book_id in library and not library[book_id]["issued"]:
        library[book_id]["issued"] = True
        print("Book issued successfully")
    else:
        print("Book not available")

def return_book(book_id):
    if book_id in library and library[book_id]["issued"]:
        library[book_id]["issued"] = False
        print("Book returned successfully")
    else:
        print("Invalid return")

def search_book(book_name):
    for book in library.values():
        if book["name"] == book_name:
            print("Book found:", book_name)
            return
    print("Book not found")

# Example usage
add_book(1, "love today ")
add_book(2, "twitter mistake")

issue_book(1)
search_book("love today")
return_book(1)

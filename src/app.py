from src.schema import Book

books = {"123": Book("Clean Code", "123")}

def borrow_book(isbn):
    # BUG: No check if book exists
    # BUG: No check if already borrowed
    book = books[isbn]
    book.is_available = False
    print(f"Borrowed {book.title}")

borrow_book("123")

from utils import books,issued_books
from show_book import *

def issue_books():
    show_books()
    name=input("Enter the name of the book: ")
    if name in books:
        print("Books available")
        books.remove(name)
        issued_books.append(name)
    else:
        print("Books not available")

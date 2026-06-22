from utils import issued_books,books
def return_books():
    name=input("enter the name of the book:")
    if name in issued_books:
        print("you can return this book")
        issued_books.remove(name)
        books.append(name)
        print("book returned")
    else:
        print("you are returning wrong book")
        
        
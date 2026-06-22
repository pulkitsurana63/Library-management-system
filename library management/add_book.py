from utils import books
def add_books():
    name=input("Enter the name of the books:")
    books.append(name)
    print("Books added")
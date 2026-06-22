from utils import books
def show_books():
    # name = input("Enter the name of the books:")
    if len(books)==0:
        print("Books not available")
    else:
        print("Books available")
        for b in books:
            print(b)
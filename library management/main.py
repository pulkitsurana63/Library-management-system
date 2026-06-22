from add_book import add_books
from show_book import show_books
from issue_book import issue_books
from return_book import return_books
def library():
    while True:
        print("\n1.add_bOOKS")
        print("2.show_books")
        print("3.issue_books")
        print("4.return_books")
        print("5.Exit")
        print("*"*50)
        
        choice=int(input("Enter the choice: "))
        
        if choice == 1:
            add_books()
        elif choice == 2:
            show_books()
        elif choice == 3:
            issue_books()
        elif choice == 4:
            return_books()
        elif choice == 5:
            print("Thank You")
            break
        else:
            print("invalid choice")
            break

library()
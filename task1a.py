#Samy's Library
class Membership:
    def __init__(self, name, ID, borrowed_books=None):
        self.name = name
        self.ID = ID
        if borrowed_books is None:
            self.__borrowed_books = []
        else:
            self.__borrowed_books = borrowed_books

    def borrow_book(self, book_title):
        self.__borrowed_books.append(book_title)
        print(f"{self.name} borrowed '{book_title}'.")

    def return_book(self, book_title):
        if book_title in self.__borrowed_books:
            self.__borrowed_books.remove(book_title)
            print(f"{self.name} returned '{book_title}'.")
        else:
            print(f"{self.name} does not have '{book_title}' borrowed.")

    def show_info(self):
        print(f"Member Name: {self.name}")
        print("Borrowed Books:")
        for book in self.__borrowed_books:
            print(f"{book}")

#name = input("Enter your name: ")
#ID = input("Enter your membership ID: ")
#member = Membership(name, ID)

#while True:
    #print("\nMenu:")
    #print("1. Borrow a book")
    #print("2. Return a book")
    #print("3. Show member info")
    #print("4. Exit")
    #choice = input("Choose an option (1-4): (Type a number) ")

    #if choice == '1':
        #book_title = input("Enter the title of the book to borrow: ")
        #member.borrow_book(book_title)
    #elif choice == '2':
        #book_title = input("Enter the title of the book to return: ")
        #member.return_book(book_title)
    #elif choice == '3':
        #member.show_info()
    #elif choice == '4':
        #print("Bye bye")
member1 = Membership("Samy", "007", ["Harry Potter by J.K. Rowling"])
member1.show_info()
member1.borrow_book("Rich Dad Poor Dad by Robert Kiyosaki")
member1.return_book("Harry Potter by J.K. Rowling")
member1.show_info()
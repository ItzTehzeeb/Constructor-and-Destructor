#Let's make a library portal!
#The class
class Library:

    def __init__(self, list_of_books, name):
        self.booksList = list_of_books
        self.name = name
        self.lendDict = {}

    #Display the book list
    def displayBooks(self):
        print("We have the following books in our library:", self.name)
        for book in self.booksList:
            print(book)

    #Check whether you can get the book
    def lendBook(self, user, book):
        if book not in self.booksList:
            print("Sorry, we don't have that book.")
        elif book in self.lendDict:
            print("The book is already being used by", self.lendDict[book])
        else:
            self.lendDict[book] = user
            print("The database has been updated. You can take the book now.")

    def addBook(self, book):
        self.booksList.append(book)
        print(book, "has been added to the book list.")

    def returnBook(self, book):
        if book in self.lendDict:
            del self.lendDict[book]
            print("Book has been returned.")
        else:
            print("That book wasn't borrowed from us.")


if __name__ == '__main__':
    books = Library(['Python', 'Diary of a Wimpy Kid', 'Harry Potter', 'Haikyu!', 'Bluelock'], "Let's Upskill")
    user_name = input("Welcome to", books.name, "library! Please enter your name: ")

    while True:
        print(f"Hello {user_name}! Please choose an option:")
        print("\n1. Display Books\n2. Lend a book\n3. Add a book\n4. Return the book\n5. Quit")

        user_choice = input("Enter your choice to continue: ")

        if user_choice not in ['1', '2', '3', '4', '5']:
            print("Please enter a valid option.")
            continue

        if user_choice == '1':
            books.displayBooks()
        elif user_choice == '2':
            book = input("Enter the name of the book that you want to lend: ")
            books.lendBook(user_name, book)
        elif user_choice == '3':
            book = input("Enter the name of the book you want to add to our library: ")
            books.addBook(book)
        elif user_choice == '4':
            book = input("Enter the name of the book you would like to return: ")
            books.returnBook(book)
        elif user_choice == '5':
            book = input(f"Thanks for using our library, {user_name}. Goodbye!")
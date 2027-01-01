from datetime import datetime, timedelta


class Book:
    def __init__(self, id, title, author):
        self.id = id
        self.title = title
        self.author = author
        self.available = True
        self.borrow_date = None
        self.due_date = None
        self.return_date = None

    def mark_borrowed(self, date):
        self.available = False
        self.borrow_date = date
        self.due_date = date + timedelta(days=14)
        self.return_date = None

    def mark_returned(self, date):
        self.available = True
        self.return_date = date

    def calculate_fine(self):
        late_days = (self.return_date - self.due_date).days
        if late_days > 0:
            return late_days * 1
        return 0


class Student:
    def __init__(self, number, name, password):
        self.number = number
        self.name = name
        self.password = password
        self.books = []

    def check_password(self, password):
        return self.password == password

    def can_borrow(self):
        return len(self.books) < 3


class Library:
    def __init__(self):
        self.books = []
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def add_book(self, book):
        self.books.append(book)

    def find_student(self, number):
        for student in self.students:
            if student.number == number:
                return student
        return None

    def find_book(self, id):
        for book in self.books:
            if book.id == id:
                return book
        return None

    def borrow_book(self, number, password, id, date):
        student = self.find_student(number)
        book = self.find_book(id)
        if student == None or student.check_password(password) == False:
            return "Access denied: wrong registration number or password"
        if book == None or book.available == False:
            return "This book is not available"
        if student.can_borrow() == False:
            return "Sorry, " + student.name + " already has 3 books"
        book.mark_borrowed(date)
        student.books.append(book)
        return student.name + " borrowed " + book.title + ". Due date: " + str(book.due_date)

    def return_book(self, number, id, date):
        student = self.find_student(number)
        book = self.find_book(id)
        if student == None or book not in student.books:
            return "This student does not have this book"
        book.mark_returned(date)
        student.books.remove(book)
        fine = book.calculate_fine()
        if fine > 0:
            return book.title + " returned late. Fine = " + str(fine) + " dinar"
        return book.title + " returned on time. No fine"

    def show_books(self):
        for book in self.books:
            if book.available:
                print(book.id, book.title, book.author, "Available")
            else:
                print(book.id, book.title, book.author, "Borrowed")


library = Library()

if __name__ == "__main__":
    print("Enter 3 students:")
    for i in range(3):
        number = input("Registration number: ")
        name = input("Name: ")
        password = input("Password: ")
        library.add_student(Student(number, name, password))

    print("\nEnter 5 books:")
    for i in range(5):
        id = input("Book ID: ")
        title = input("Title: ")
        author = input("Author: ")
        library.add_book(Book(id, title, author))

    while True:
        choice = input("\n1-Borrow  2-Return  3-Show books  4-Exit : ")
        if choice == "1":
            number = input("Registration number: ")
            password = input("Password: ")
            id = input("Book ID: ")
            date = datetime.strptime(input("Date (YYYY-MM-DD): "), "%Y-%m-%d").date()
            print(library.borrow_book(number, password, id, date))
        elif choice == "2":
            number = input("Registration number: ")
            id = input("Book ID: ")
            date = datetime.strptime(input("Date (YYYY-MM-DD): "), "%Y-%m-%d").date()
            print(library.return_book(number, id, date))
        elif choice == "3":
            library.show_books()
        elif choice == "4":
            break

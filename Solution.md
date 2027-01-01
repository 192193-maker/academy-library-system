# Academy Library - Book Borrowing System

---

## Required 1: Classes, Attributes and Methods

### The classes and why we need them

| Class | Justification |
|---|---|
| **Book** | Each book has an ID number, a title and an author, and it is available or borrowed. The book also keeps its borrowing date, due date and return date, so it can calculate the fine. |
| **Student** | Each student has a registration number and a name. He also has a password for the library system, and a list of the books he borrowed (max 3). |
| **Library** | It keeps all the books and all the students. It checks the student's password and does the borrowing and returning. |

### Attributes and methods of each class

**Book**

| Attributes | Methods |
|---|---|
| `id` - book ID number | `mark_borrowed(date)` - makes the book borrowed, saves the borrowing date and the due date (+14 days) |
| `title` | `mark_returned(date)` - makes the book available and saves the return date |
| `author` | `calculate_fine()` - returns the fine (1 dinar for each late day) |
| `available` - True or False | |
| `borrow_date`, `due_date`, `return_date` | |

**Student**

| Attributes | Methods |
|---|---|
| `number` - registration number | `check_password(password)` - checks if the password is correct |
| `name` | `can_borrow()` - True if the student has less than 3 books |
| `password` - library password | |
| `books` - list of borrowed books | |

**Library**

| Attributes | Methods |
|---|---|
| `books` - list of all books | `add_student(student)`, `add_book(book)` |
| `students` - list of all students | `find_student(number)`, `find_book(id)` |
| | `borrow_book(number, password, id, date)` |
| | `return_book(number, id, date)` |
| | `show_books()` |

---

## Required 2: UML Class Diagram

![UML Class Diagram](class_diagram.png)

**Relationships and multiplicity:**

| Relationship | Multiplicity | Meaning |
|---|---|---|
| Library - Student | 1 to 0..* | One library has many registered students. |
| Library - Book | 1 to 0..* | One library has many books. |
| Student - Book (borrows) | 0..1 to 0..3 | A student can borrow 0 to 3 books at the same time. A book is borrowed by no student or by one student only. |

---

## Required 3: Python Code

```python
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
```

### How the program handles borrowing

`borrow_book(number, password, id, date)`:
1. Finds the student and checks the password with `check_password()`. If the student is not registered or the password is wrong -> **Access denied**.
2. Checks that the book is **available**.
3. Checks that the student has less than 3 books with `can_borrow()`.
4. Calls `book.mark_borrowed(date)`: the book becomes borrowed, the **borrowing date** is saved, and the **due date = borrowing date + 14 days**.
5. Adds the book to the student's list.

### How the program handles returning

`return_book(number, id, date)`:
1. Checks that this student has this book.
2. Calls `book.mark_returned(date)`: the book becomes available and the **return date** is saved.
3. Removes the book from the student's list.
4. Calls `book.calculate_fine()` to get the fine.

### How the program calculates the fine

`calculate_fine()`:
```
late_days = return_date - due_date
if late_days > 0:  fine = late_days * 1 dinar
else:              fine = 0
```

**Example from the output:** Sara borrowed *Database Systems* on 2026-12-03 -> due date 2026-12-17. She returned it on 2026-12-22 -> 5 days late -> fine = 5 * 1 = **5 dinars**.
Ahmed returned *Python Basics* on 2026-12-10, before the due date 2026-12-15 -> **no fine**.

### Program output

First we enter 3 students, then 5 books, then we borrow and return books.
(The values after `:` are what the user typed.)

```text
Enter 3 students:
Registration number: 101
Name: Ahmed
Password: a111
Registration number: 102
Name: Sara
Password: s222
Registration number: 103
Name: Omar
Password: o333

Enter 5 books:
Book ID: 1
Title: Python Basics
Author: John Smith
Book ID: 2
Title: Data Structures
Author: Mark Allen
Book ID: 3
Title: Clean Code
Author: Robert Martin
Book ID: 4
Title: Database Systems
Author: Elmasri
Book ID: 5
Title: Computer Networks
Author: Tanenbaum

1-Borrow  2-Return  3-Show books  4-Exit : 1
Registration number: 101
Password: a111
Book ID: 1
Date (YYYY-MM-DD): 2026-12-01
Ahmed borrowed Python Basics. Due date: 2026-12-15

1-Borrow  2-Return  3-Show books  4-Exit : 1
Registration number: 101
Password: a111
Book ID: 2
Date (YYYY-MM-DD): 2026-12-01
Ahmed borrowed Data Structures. Due date: 2026-12-15

1-Borrow  2-Return  3-Show books  4-Exit : 1
Registration number: 101
Password: a111
Book ID: 3
Date (YYYY-MM-DD): 2026-12-01
Ahmed borrowed Clean Code. Due date: 2026-12-15

1-Borrow  2-Return  3-Show books  4-Exit : 1
Registration number: 101
Password: a111
Book ID: 4
Date (YYYY-MM-DD): 2026-12-02
Sorry, Ahmed already has 3 books

1-Borrow  2-Return  3-Show books  4-Exit : 1
Registration number: 102
Password: s222
Book ID: 1
Date (YYYY-MM-DD): 2026-12-02
This book is not available

1-Borrow  2-Return  3-Show books  4-Exit : 1
Registration number: 102
Password: s222
Book ID: 4
Date (YYYY-MM-DD): 2026-12-03
Sara borrowed Database Systems. Due date: 2026-12-17

1-Borrow  2-Return  3-Show books  4-Exit : 1
Registration number: 103
Password: wrong
Book ID: 5
Date (YYYY-MM-DD): 2026-12-03
Access denied: wrong registration number or password

1-Borrow  2-Return  3-Show books  4-Exit : 3
1 Python Basics John Smith Borrowed
2 Data Structures Mark Allen Borrowed
3 Clean Code Robert Martin Borrowed
4 Database Systems Elmasri Borrowed
5 Computer Networks Tanenbaum Available

1-Borrow  2-Return  3-Show books  4-Exit : 2
Registration number: 101
Book ID: 1
Date (YYYY-MM-DD): 2026-12-10
Python Basics returned on time. No fine

1-Borrow  2-Return  3-Show books  4-Exit : 2
Registration number: 102
Book ID: 4
Date (YYYY-MM-DD): 2026-12-22
Database Systems returned late. Fine = 5 dinar

1-Borrow  2-Return  3-Show books  4-Exit : 3
1 Python Basics John Smith Available
2 Data Structures Mark Allen Borrowed
3 Clean Code Robert Martin Borrowed
4 Database Systems Elmasri Available
5 Computer Networks Tanenbaum Available

1-Borrow  2-Return  3-Show books  4-Exit : 4
```

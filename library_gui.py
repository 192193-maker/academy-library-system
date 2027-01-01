import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from library_system import library, Student, Book


def show_books():
    books_list.delete(0, tk.END)
    for book in library.books:
        if book.available:
            books_list.insert(tk.END, book.id + " - " + book.title + " - " + book.author + " - Available")
        else:
            books_list.insert(tk.END, book.id + " - " + book.title + " - " + book.author + " - Borrowed")


def get_date():
    try:
        return datetime.strptime(date_box.get(), "%Y-%m-%d").date()
    except ValueError:
        messagebox.showerror("Error", "Date must be like 2026-12-01")
        return None


def add_student():
    library.add_student(Student(number_box.get(), name_box.get(), password_box.get()))
    messagebox.showinfo("Done", "Student added")


def add_book():
    library.add_book(Book(id_box.get(), title_box.get(), author_box.get()))
    show_books()


def borrow():
    date = get_date()
    if date != None:
        messagebox.showinfo("Borrow", library.borrow_book(number_box.get(), password_box.get(), id_box.get(), date))
        show_books()


def return_book():
    date = get_date()
    if date != None:
        messagebox.showinfo("Return", library.return_book(number_box.get(), id_box.get(), date))
        show_books()


window = tk.Tk()
window.title("Academy Library")

tk.Label(window, text="Registration No").grid(row=0, column=0)
number_box = tk.Entry(window)
number_box.grid(row=0, column=1)

tk.Label(window, text="Name").grid(row=1, column=0)
name_box = tk.Entry(window)
name_box.grid(row=1, column=1)

tk.Label(window, text="Password").grid(row=2, column=0)
password_box = tk.Entry(window)
password_box.grid(row=2, column=1)

tk.Label(window, text="Book ID").grid(row=3, column=0)
id_box = tk.Entry(window)
id_box.grid(row=3, column=1)

tk.Label(window, text="Title").grid(row=4, column=0)
title_box = tk.Entry(window)
title_box.grid(row=4, column=1)

tk.Label(window, text="Author").grid(row=5, column=0)
author_box = tk.Entry(window)
author_box.grid(row=5, column=1)

tk.Label(window, text="Date (YYYY-MM-DD)").grid(row=6, column=0)
date_box = tk.Entry(window)
date_box.grid(row=6, column=1)

tk.Button(window, text="Add Student", command=add_student).grid(row=7, column=0)
tk.Button(window, text="Add Book", command=add_book).grid(row=7, column=1)
tk.Button(window, text="Borrow", command=borrow).grid(row=8, column=0)
tk.Button(window, text="Return", command=return_book).grid(row=8, column=1)

books_list = tk.Listbox(window, width=50)
books_list.grid(row=9, column=0, columnspan=2)

window.mainloop()

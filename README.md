# Academy Library System

A simple Python OOP program to manage book borrowing in an academy library.

## Rules
- Each book has an ID, a title and an author, and is available or borrowed.
- Only registered students with a library password can borrow books.
- A student can have at most 3 borrowed books at the same time.
- A book is due 14 days after the borrowing date.
- Late return: fine of 1 dinar for each day of delay.

## Files
| File | Description |
|---|---|
| `library_system.py` | The classes (`Book`, `Student`, `Library`) and the console program |
| `library_gui.py` | A simple window (tkinter) that uses the same classes |
| `Solution.md` | The full assignment solution: classes, UML, code, explanation and output |
| `class_diagram.png` | UML class diagram |
| `use_case.png` | Use case diagram |

## How to run
```
python library_system.py    # console version
python library_gui.py       # window version
```

![UML Class Diagram](class_diagram.png)

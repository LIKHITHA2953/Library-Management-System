# Library Management System

## Project Description

The Library Management System is a simple Python-based console application that helps manage books and borrowing activities in a library.

Users can view available books, search for books using their title or ISBN, borrow books, return books, and view borrowing history.

The application uses JSON to store data, so the information is maintained even after closing the program.

## Features

- List all books in the library.
- Search books by title or ISBN.
- Borrow a book using its ISBN.
- Return borrowed books.
- View borrowing history.
- Prevent borrowing a book that is already borrowed.
- Store book, member, and borrowing details using JSON.
- Display a menu-driven interface.

## Technologies Used

- Python 3
- JSON
- Lists and Dictionaries
- Object-Oriented Programming
- Pytest (for testing)

## Project Structure

```text
Library-Management-System/
│
├── README.md
│
└── src/
    ├── main.py
    ├── book.py
    ├── member.py
    ├── loan.py
    └── data.json
```

## Requirements

- Python 3.x
- Any Python-supported code editor (VS Code recommended)

## How to Run the Project

**Step 1: Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

**Step 2: Open the project folder**

```bash
cd Library-Management-System
```

**Step 3: Navigate to the source folder**

```bash
cd src
```

**Step 4: Run the application**

```bash
python main.py
```

## Application Menu

```text
========== LIBRARY MANAGEMENT SYSTEM ==========

1. List All Books
2. Search Books
3. Borrow a Book
4. Return a Book
5. View Borrowing History
6. Exit
```

## Data Storage

The application uses a `data.json` file to store:

- Book details
- Member details
- Borrowing records
- Due dates and borrowing status

## Learning Outcomes

Through this project, I practised:

- Python programming fundamentals.
- Object-Oriented Programming.
- Working with lists and dictionaries.
- Reading and writing JSON files.
- Implementing menu-driven applications.
- Organizing Python code into multiple modules.




import json
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "data.json")


def load_data():
    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)
data = load_data()
print(data)


def list_all_books():
    data = load_data()

    print("\n========== ALL BOOKS ==========")

    if not data["books"]:
        print("No books available in the library.")
        return

    for book in data["books"]:
        print("\nTitle:", book["title"])
        print("Author:", book["author"])
        print("Genre:", book["genre"])
        print("ISBN:", book["isbn"])
        print("-----------------------------")


def search_books():
    data = load_data()

    search_value = input("\nEnter book ISBN or title: ").strip().lower()

    if not search_value:
        print("Search value cannot be empty.")
        return

    found = False

    for book in data["books"]:
        if (search_value == book["isbn"].lower() or
                search_value in book["title"].lower()):

            print("\nBook Found!")
            print("Title:", book["title"])
            print("Author:", book["author"])
            print("Genre:", book["genre"])
            print("ISBN:", book["isbn"])

            found = True

    if not found:
        print("No matching book found.")


def borrow_book():
    data = load_data()

    print("\n========== BORROW A BOOK ==========")

    isbn = input("Enter Book ISBN: ").strip()
    member_email = input("Enter Member Email: ").strip().lower()
    due_date = input("Enter Due Date (YYYY-MM-DD): ").strip()

    # Check whether the book exists
    book = None

    for item in data["books"]:
        if item["isbn"] == isbn:
            book = item
            break

    if book is None:
        print("Book not found!")
        return

    # Check whether the member exists
    member_exists = False

    for member in data["members"]:
        if member["email"].lower() == member_email:
            member_exists = True
            break

    if not member_exists:
        print("Member not found!")
        return

    # Check whether the book is already borrowed
    for loan in data["loans"]:
        if loan["book_isbn"] == isbn and loan["status"] == "Borrowed":
            print("This book is already borrowed!")
            return

    # Create loan record
    new_loan = {
        "book_isbn": isbn,
        "member_email": member_email,
        "due_date": due_date,
        "status": "Borrowed"
    }

    data["loans"].append(new_loan)

    save_data(data)

    print("\nBook borrowed successfully!")
    print("Book:", book["title"])
    print("Borrowed by:", member_email)
    print("Due Date:", due_date)



def return_book():
    data = load_data()

    print("\n========== RETURN A BOOK ==========")

    isbn = input("Enter Book ISBN: ").strip()

    loan_found = False

    for loan in data["loans"]:
        if loan["book_isbn"] == isbn and loan["status"] == "Borrowed":

            loan["status"] = "Returned"
            loan_found = True
            break

    if loan_found:
        save_data(data)
        print("\nBook returned successfully!")

    else:
        print("\nThis book is not currently borrowed.")


def view_borrowing_history():
    data = load_data()

    print("\n========== BORROWING HISTORY ==========")

    if not data["loans"]:
        print("No borrowing records found.")
        return

    for index, loan in enumerate(data["loans"], start=1):

        print(f"\nRecord {index}")

        print("Book ISBN:", loan["book_isbn"])
        print("Member Email:", loan["member_email"])
        print("Due Date:", loan["due_date"])
        print("Status:", loan["status"])

        print("-----------------------------")


def display_menu():
    print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")
    print("1. List All Books")
    print("2. Search Books")
    print("3. Borrow a Book")
    print("4. Return a Book")
    print("5. View Borrowing History")
    print("6. Exit")


def main():
    while True:
        display_menu()

        choice = input("\nEnter your choice (1-6): ")

        if choice == "1":
            list_all_books()

        elif choice == "2":
            search_books()

        elif choice == "3":
            borrow_book()

        elif choice == "4":
            return_book()

        elif choice == "5":
            view_borrowing_history()

        elif choice == "6":
            print("Thank you for using Library Management System!")
            break

        else:
            print("Invalid choice! Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()

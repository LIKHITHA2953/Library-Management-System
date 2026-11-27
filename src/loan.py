
class Loan:
    def __init__(self, book_isbn, member_email, due_date):
        self.book_isbn = book_isbn
        self.member_email = member_email
        self.due_date = due_date

    def display_details(self):
        print("Book ISBN:", self.book_isbn)
        print("Member Email:", self.member_email)
        print("Due Date:", self.due_date)

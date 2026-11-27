
class Member:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def display_details(self):
        print("Member Name:", self.name)
        print("Member Email:", self.email)

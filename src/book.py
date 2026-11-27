
class Book:
    def __init__(self, title, author, genre, isbn):
        self.title = title
        self.author = author
        self.genre = genre
        self.isbn = isbn

    def display_details(self):
        print("Book Title:", self.title)
        print("Author:", self.author)
        print("Genre:", self.genre)
        print("ISBN:", self.isbn)

class Book:
    def __init__(self,title,author,book_id):
        self.title = title
        self.author = author
        self.book_id = book_id
        self.status = "Available"
    def display(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Book ID: {self.book_id}")
        print(f"Status: {self.status}")
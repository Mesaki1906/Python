# Library System

# Create class book:

class Book:

    # Function for book

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    # Function to borrow book

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            print(f"You have borrowed '{self.title}' by {self.author}.")
        else:
            print(f"Sorry, '{self.title}' is already borrowed!!")

    # Return Book function

    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed = False
            print(f"You have returned '{self.title}' by {self.author}")
        else:
            print(f"'{self.title}' was not borrowed in the first place!!")

# Creating the three books

book1 = Book("Harry Potter", "JK Rowling")
book2 = Book("The Shining", "Stephen King")
book3 = Book("Never Flinch", "Stephen King")

# Dorrow and return

book1.borrow()
book2.borrow()
book3.borrow()

book1.return_book()
book2.return_book()
book3.return_book()

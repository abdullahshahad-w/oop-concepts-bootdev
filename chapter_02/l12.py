class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author


class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def remove_book(self, book):
        keep_books = []

        for i in self.books:
            if i.title != book.title or i.author != book.author:
                keep_books.append(i)

        self.books = keep_books

    def search_books(self, search_string):
        found_books = []

        for book in self.books:
            if search_string.lower() in book.title.lower() or search_string.lower() in book.author.lower():
                found_books.append(book)

        return found_books
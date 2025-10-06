from .exceptions import OutOfStockError, MaxBooksReachedError
from .book import Book
from .user import User

class Library:
    def __init__(self):
        self.books = {}
        self.users = {}

    def add_book(self, book):
        self.books[book.title] = book

    def add_user(self, user):
        self.users[user.name] = user

    def borrow_book(self, user_name, book_title):
        if user_name not in self.users:
            raise ValueError(f"Usuário {user_name} não encontrado.")
        if book_title not in self.books:
            raise ValueError(f"Livro {book_title} não encontrado.")

        user = self.users[user_name]
        book = self.books[book_title]

        if book.quantity <= 0:
            raise OutOfStockError(f"Livro '{book.title}' está fora de estoque.")

        if len(user.borrowed_books) >= user.MAX_BOOKS:
            raise MaxBooksReachedError(f"O usuário {user.name} já tem o limite de {user.MAX_BOOKS} livros.")

        book.decrease_quantity()
        user.borrow_book(book)
        return True

    def return_book(self, user_name, book_title):
        if user_name not in self.users:
            raise ValueError(f"Usuário {user_name} não encontrado.")
        if book_title not in self.books:
            raise ValueError(f"Livro {book_title} não encontrado.")
        
        user = self.users[user_name]
        book = self.books[book_title]

        if book not in user.borrowed_books:
            raise ValueError("Este livro não foi emprestado por este usuário.")

        book.increase_quantity()
        user.return_book(book)
        return True

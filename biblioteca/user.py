class User:
    MAX_BOOKS = 3

    def __init__(self, name):
        self.name = name
        self.borrowed_books = []

    def borrow_book(self, book):
        if len(self.borrowed_books) >= self.MAX_BOOKS:
            from .exceptions import MaxBooksReachedError
            raise MaxBooksReachedError(f"O usuário {self.name} atingiu o limite de {self.MAX_BOOKS} livros.")
        self.borrowed_books.append(book)

    def return_book(self, book):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
        else:
            raise ValueError("O usuário não emprestou este livro.")

    def __repr__(self):
        return f"User(name='{self.name}', borrowed_books={len(self.borrowed_books)})"

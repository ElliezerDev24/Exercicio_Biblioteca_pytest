import pytest
from biblioteca.library import Library
from biblioteca.book import Book
from biblioteca.user import User
from biblioteca.exceptions import OutOfStockError, MaxBooksReachedError

@pytest.fixture
def setup_library():
    library = Library()
    book1 = Book("The Hobbit", "J.R.R. Tolkien", 1)
    book2 = Book("The Lord of the Rings", "J.R.R. Tolkien", 0)
    user1 = User("Frodo")
    user2 = User("Bilbo")

    library.add_book(book1)
    library.add_book(book2)
    library.add_user(user1)
    library.add_user(user2)
    
    return library, book1, book2, user1, user2

# ... código anterior ...

def test_borrow_when_user_at_max_books(setup_library):
    library, book1, _, user2, _ = setup_library
    
    # Empresta 3 livros para o usuário2
    book_a = Book("Book A", "Author A", 1)
    book_b = Book("Book B", "Author B", 1)
    book_c = Book("Book C", "Author C", 1)
    library.add_book(book_a)
    library.add_book(book_b)
    library.add_book(book_c)
    
    library.borrow_book(user2.name, book_a.title)
    library.borrow_book(user2.name, book_b.title)
    library.borrow_book(user2.name, book_c.title)
    
    # A regex agora permite qualquer nome de usuário antes da frase.
    # O padrão '.*' casa com zero ou mais caracteres.
    with pytest.raises(MaxBooksReachedError, match=r".*atingiu o limite de 3 livros."):
        library.borrow_book(user2.name, book1.title)


def test_borrow_when_user_at_max_books(setup_library):
    library, book1, _, user2, _ = setup_library
    
    # Empresta 3 livros para o usuário2
    book_a = Book("Book A", "Author A", 1)
    book_b = Book("Book B", "Author B", 1)
    book_c = Book("Book C", "Author C", 1)
    library.add_book(book_a)
    library.add_book(book_b)
    library.add_book(book_c)
    
    library.borrow_book(user2.name, book_a.title)
    library.borrow_book(user2.name, book_b.title)
    library.borrow_book(user2.name, book_c.title)

    with pytest.raises(MaxBooksReachedError, match="atingiu o limite de 3 livros."):
        library.borrow_book(user2.name, book1.title)

def test_return_book_successfully(setup_library):
    library, book1, _, user1, _ = setup_library
    
    library.borrow_book(user1.name, book1.title)
    library.return_book(user1.name, book1.title)
    
    assert book1.quantity == 1
    assert len(user1.borrowed_books) == 0

def test_return_book_not_borrowed_by_user(setup_library):
    library, book1, _, user2, _ = setup_library
    
    with pytest.raises(ValueError, match="Este livro não foi emprestado por este usuário."):
        library.return_book(user2.name, book1.title)

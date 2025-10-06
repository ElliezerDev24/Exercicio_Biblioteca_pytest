import pytest
from biblioteca.user import User
from biblioteca.book import Book
from biblioteca.exceptions import MaxBooksReachedError

def test_create_valid_user():
    user = User("Alice")
    assert user.name == "Alice"
    assert user.borrowed_books == []

def test_borrow_books_up_to_limit():
    user = User("Bob")
    book1 = Book("Book 1", "Author 1", 1)
    book2 = Book("Book 2", "Author 2", 1)
    book3 = Book("Book 3", "Author 3", 1)
    
    user.borrow_book(book1)
    user.borrow_book(book2)
    user.borrow_book(book3)
    
    assert len(user.borrowed_books) == 3

def test_borrow_books_over_limit():
    user = User("Charlie")
    book1 = Book("Book 1", "Author 1", 1)
    book2 = Book("Book 2", "Author 2", 1)
    book3 = Book("Book 3", "Author 3", 1)
    book4 = Book("Book 4", "Author 4", 1)
    
    user.borrow_book(book1)
    user.borrow_book(book2)
    user.borrow_book(book3)
    
    with pytest.raises(MaxBooksReachedError, match="atingiu o limite de 3 livros."):
        user.borrow_book(book4)

def test_return_book_successfully():
    user = User("Dave")
    book = Book("Returnable Book", "Return Author", 1)
    user.borrow_book(book)
    user.return_book(book)
    assert len(user.borrowed_books) == 0

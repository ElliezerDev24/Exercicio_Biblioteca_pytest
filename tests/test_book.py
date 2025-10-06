import pytest
from biblioteca.book import Book

def test_create_valid_book():
    book = Book("The Hitchhiker's Guide to the Galaxy", "Douglas Adams", 5)
    assert book.title == "The Hitchhiker's Guide to the Galaxy"
    assert book.author == "Douglas Adams"
    assert book.quantity == 5

def test_create_book_with_negative_quantity():
    with pytest.raises(ValueError, match="A quantidade não pode ser negativa."):
        Book("Invalid Book", "Invalid Author", -1)

def test_decrease_book_quantity():
    book = Book("Dune", "Frank Herbert", 2)
    book.decrease_quantity()
    assert book.quantity == 1

def test_decrease_quantity_of_zero_stock():
    book = Book("Empty Book", "Someone", 0)
    with pytest.raises(ValueError, match="Não há mais exemplares disponíveis."):
        book.decrease_quantity()

def test_increase_book_quantity():
    book = Book("Dune", "Frank Herbert", 2)
    book.increase_quantity()
    assert book.quantity == 3

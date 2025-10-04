# tests/test_book.py

import pytest
from biblioteca.book import Book

def test_create_book():
    book = Book("Python para Iniciantes", "Autor X", 10)
    assert book.title == "Python para Iniciantes"
    assert book.author == "Autor X"
    assert book.stock == 10

def test_increase_stock():
    book = Book("Python para Iniciantes", "Autor X", 10)
    book.increase_stock(5)
    assert book.stock == 15

def test_decrease_stock():
    book = Book("Python para Iniciantes", "Autor X", 10)
    book.decrease_stock(3)
    assert book.stock == 7

def test_decrease_stock_error():
    book = Book("Python para Iniciantes", "Autor X", 10)
    with pytest.raises(ValueError):
        book.decrease_stock(15)

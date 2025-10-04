# tests/test_library.py (continuando)

def test_reservation_queue():
    library = Library()
    book = Book("Python para Iniciantes", "Autor X", 1)
    user1 = User("João")
    user2 = User("Maria")
    user3 = User("Ana")

    library.add_book(book)
    library.register_user(user1)
    library.register_user(user2)
    library.register_user(user3)

    # João pega o único exemplar
    library.borrow_book(user1, book)
    assert book.stock == 0
    assert book in user1.borrowed_books

    # Maria tenta pegar -> entra na fila
    library.borrow_book(user2, book)
    assert user2 not in user2.borrowed_books
    assert library.reservations[book][0] == user2

    # Ana também tenta -> entra na fila depois
    library.borrow_book(user3, book)
    assert library.reservations[book][1] == user3

    # João devolve o livro -> Maria recebe automaticamente
    library.return_book(user1, book)
    assert book.stock == 0
    assert book in user2.borrowed_books
    assert user1.borrowed_books == []
    assert len(library.reservations[book]) == 1  # Ana ainda na fila

    # Maria devolve -> Ana recebe automaticamente
    library.return_book(user2, book)
    assert book.stock == 0
    assert book in user3.borrowed_books
    assert len(library.reservations[book]) == 0

    # Ana devolve -> estoque volta ao normal
    library.return_book(user3, book)
    assert book.stock == 1

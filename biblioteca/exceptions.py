#Exeções especificas para cada classe
class LibraryError(Exception):
    """Exceção base para erros da biblioteca."""
    pass

class OutOfStockError(LibraryError):
    """Exceção para quando um livro está fora de estoque."""
    pass

class MaxBooksReachedError(LibraryError):
    """Exceção para quando um usuário atinge o limite de livros emprestados."""
    pass

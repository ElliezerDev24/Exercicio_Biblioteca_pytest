#exceptions.py
#\biblioteca\biblioteca\exceptions.py


# Exceções específicas para cada classe da biblioteca

class ErroBiblioteca(Exception):
    """Exceção base para erros da biblioteca."""
    pass

class LivroForaDeEstoqueErro(ErroBiblioteca):
    """Exceção para quando um livro está fora de estoque."""
    pass

class LimiteLivrosAtingidoErro(ErroBiblioteca):
    """Exceção para quando um usuário atinge o limite de livros emprestados."""
    pass
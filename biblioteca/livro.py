#livro.py
#\biblioteca\biblioteca\livro.py

class Livro:
    def __init__(self, titulo, autor, quantidade):
        """
        Inicializa um novo livro.

        :param titulo: Título do livro.
        :param autor: Autor do livro.
        :param quantidade: Quantidade disponível na biblioteca.
        """
        self.titulo = titulo
        self.autor = autor
        self.quantidade = quantidade
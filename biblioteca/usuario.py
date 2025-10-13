#usuario.py
# \biblioteca\biblioteca\usuario.py


# Classe que representa um usuário da biblioteca

class Usuario:
    LIMITE_LIVROS = 3  # Limite máximo de livros que o usuário pode pegar emprestado

    def __init__(self, nome):
        """
        Inicializa um novo usuário.

        :param nome: Nome do usuário.
        """
        self.nome = nome
        self.livros_emprestados = []  # Lista de livros que o usuário pegou emprestado
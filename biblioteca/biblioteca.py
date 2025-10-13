#biblioteca.py
# \biblioteca\biblioteca\biblioteca.py

from biblioteca.livro import Livro
from biblioteca.usuario import Usuario
from biblioteca.exceptions import LivroForaDeEstoqueErro, LimiteLivrosAtingidoErro

# Classe principal que gerencia a biblioteca
class Biblioteca:
    def __init__(self):
        """
        Inicializa a biblioteca com dicionários de livros e usuários.
        """
        self.livros = {}    # Dicionário de livros, chave: título, valor: objeto Livro
        self.usuarios = {}  # Dicionário de usuários, chave: nome, valor: objeto Usuario

    def adicionar_livro(self, livro):
        """
        Adiciona um livro à biblioteca.

        :param livro: Objeto Livro a ser adicionado.
        """
        self.livros[livro.titulo] = livro

    def adicionar_usuario(self, usuario):
        """
        Adiciona um usuário à biblioteca.

        :param usuario: Objeto Usuario a ser adicionado.
        """
        self.usuarios[usuario.nome] = usuario

    def emprestar_livro(self, nome_usuario, titulo_livro):
        """
        Realiza o empréstimo de um livro para um usuário.

        :param nome_usuario: Nome do usuário que irá pegar o livro.
        :param titulo_livro: Título do livro a ser emprestado.
        :raises LivroForaDeEstoqueErro: Se o livro não estiver disponível.
        :raises LimiteLivrosAtingidoErro: Se o usuário já atingiu o limite de livros.
        """
        if nome_usuario not in self.usuarios:
            raise ValueError(f"Usuário {nome_usuario} não encontrado.")
        if titulo_livro not in self.livros:
            raise ValueError(f"Livro {titulo_livro} não encontrado.")

        usuario = self.usuarios[nome_usuario]
        livro = self.livros[titulo_livro]

        # Verifica se o livro está disponível
        if livro.quantidade <= 0:
            raise LivroForaDeEstoqueErro(f"Livro '{livro.titulo}' está fora de estoque.")

        # Verifica se o usuário já atingiu o limite de livros
        if len(usuario.livros_emprestados) >= usuario.LIMITE_LIVROS:
            raise LimiteLivrosAtingidoErro(f"O usuário {usuario.nome} já tem o limite de {usuario.LIMITE_LIVROS} livros.")

        # Realiza o empréstimo
        usuario.livros_emprestados.append(livro)
        livro.quantidade -= 1

    def devolver_livro(self, nome_usuario, titulo_livro):
        """
        Realiza a devolução de um livro por um usuário.

        :param nome_usuario: Nome do usuário que irá devolver o livro.
        :param titulo_livro: Título do livro a ser devolvido.
        """
        if nome_usuario not in self.usuarios:
            raise ValueError(f"Usuário {nome_usuario} não encontrado.")
        if titulo_livro not in self.livros:
            raise ValueError(f"Livro {titulo_livro} não encontrado.")

        usuario = self.usuarios[nome_usuario]
        livro = self.livros[titulo_livro]

        # Verifica se o usuário realmente pegou esse livro emprestado
        if livro not in usuario.livros_emprestados:
            raise ValueError(f"O usuário {usuario.nome} não pegou o livro '{livro.titulo}' emprestado.")

        # Realiza a devolução
        usuario.livros_emprestados.remove(livro)
        livro.quantidade += 1
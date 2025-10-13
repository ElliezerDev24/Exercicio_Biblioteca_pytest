#test_biblioteca.py
# \biblioteca\tests\test_biblioteca.py

import pytest
from biblioteca.biblioteca import Biblioteca
from biblioteca.livro import Livro
from biblioteca.usuario import Usuario
from biblioteca.exceptions import LivroForaDeEstoqueErro, LimiteLivrosAtingidoErro

# Testa a adição de livro e usuário na biblioteca
def test_adicionar_livro_e_usuario():
    biblioteca = Biblioteca()
    livro = Livro("Capitães da Areia", "Jorge Amado", 3)
    usuario = Usuario("Pedro")
    biblioteca.adicionar_livro(livro)
    biblioteca.adicionar_usuario(usuario)
    assert "Capitães da Areia" in biblioteca.livros
    assert "Pedro" in biblioteca.usuarios

# Testa empréstimo de livro com sucesso
def test_emprestar_livro_sucesso():
    biblioteca = Biblioteca()
    livro = Livro("Vidas Secas", "Graciliano Ramos", 2)
    usuario = Usuario("Ana")
    biblioteca.adicionar_livro(livro)
    biblioteca.adicionar_usuario(usuario)
    biblioteca.emprestar_livro("Ana", "Vidas Secas")
    assert livro in usuario.livros_emprestados
    assert livro.quantidade == 1

# Testa erro ao emprestar livro fora de estoque
def test_emprestar_livro_fora_de_estoque():
    biblioteca = Biblioteca()
    livro = Livro("Memórias Póstumas", "Machado de Assis", 0)
    usuario = Usuario("Carlos")
    biblioteca.adicionar_livro(livro)
    biblioteca.adicionar_usuario(usuario)
    with pytest.raises(LivroForaDeEstoqueErro):
        biblioteca.emprestar_livro("Carlos", "Memórias Póstumas")

# Testa erro ao emprestar livro quando usuário atinge o limite
def test_emprestar_livro_limite_usuario():
    biblioteca = Biblioteca()
    livro = Livro("Senhora", "José de Alencar", 1)
    usuario = Usuario("Beatriz")
    usuario.livros_emprestados = [livro, livro, livro]
    biblioteca.adicionar_livro(livro)
    biblioteca.adicionar_usuario(usuario)
    with pytest.raises(LimiteLivrosAtingidoErro):
        biblioteca.emprestar_livro("Beatriz", "Senhora")

# Testa devolução de livro
def test_devolver_livro():
    biblioteca = Biblioteca()
    livro = Livro("Iracema", "José de Alencar", 1)
    usuario = Usuario("Lucas")
    biblioteca.adicionar_livro(livro)
    biblioteca.adicionar_usuario(usuario)
    biblioteca.emprestar_livro("Lucas", "Iracema")
    biblioteca.devolver_livro("Lucas", "Iracema")
    assert livro not in usuario.livros_emprestados
    assert livro.quantidade == 1
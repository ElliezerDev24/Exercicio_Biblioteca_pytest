#test_livro.py
# \biblioteca\tests\test_livro.py

from biblioteca.livro import Livro

# Testa a criação de um livro
def test_criacao_livro():
    livro = Livro("Dom Casmurro", "Machado de Assis", 5)
    assert livro.titulo == "Dom Casmurro"
    assert livro.autor == "Machado de Assis"
    assert livro.quantidade == 5

# Testa alteração da quantidade de livros
def test_alteracao_quantidade():
    livro = Livro("O Pequeno Príncipe", "Antoine de Saint-Exupéry", 2)
    livro.quantidade -= 1
    assert livro.quantidade == 1
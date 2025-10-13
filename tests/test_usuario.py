#test_usuario.py
# \biblioteca\tests\test_usuario.py

import pytest
from biblioteca.usuario import Usuario

# Testa a criação de um usuário
def test_criacao_usuario():
    usuario = Usuario("Maria")
    assert usuario.nome == "Maria"
    assert usuario.livros_emprestados == []

# Testa o limite de livros emprestados
def test_limite_livros_usuario():
    usuario = Usuario("João")
    usuario.livros_emprestados = ["Livro 1", "Livro 2", "Livro 3"]
    assert len(usuario.livros_emprestados) == usuario.LIMITE_LIVROS
from aluno import Aluno
from bibliotecario import Bibliotecario
from livro import Livro
from biblioteca import Biblioteca
from emprestimo import Emprestimo


biblioteca = Biblioteca("Biblioteca Central")

livro1 = Livro("Pai Rico, Pai Pobre", "Robert Kiyosaki")
livro2 = Livro("Os Segredos da Mente Milionária", "T. Harv Eker")
livro3 = Livro("Do Mil ao Milhão", "Thiago Nigro")

biblioteca.adicionar_livro(livro1)
biblioteca.adicionar_livro(livro2)
biblioteca.adicionar_livro(livro3)

biblioteca.listar_livros()

aluno = Aluno("Daniel", 20, "12345678")

aluno.apresentar()
aluno.falar()

bibliotecario = Bibliotecario("Carlos", 35, "Bibliotecário")

bibliotecario.apresentar()
bibliotecario.falar()

emprestimo = Emprestimo(aluno, livro1)

emprestimo.realizar_emprestimo()

emprestimo.informacoes()

emprestimo2 = Emprestimo(aluno, livro1)
emprestimo2.realizar_emprestimo()

emprestimo.devolver_livro()

emprestimo.informacoes()

biblioteca.listar_livros()

from aluno import Aluno
from livro import Livro
class Emprestimo:
    def __init__(self, aluno, livro):
        if not isinstance(aluno, Aluno):
            print("O aluno deve ser um objeto da classe Aluno.")
            return

        if not isinstance(livro, Livro):
            print("O livro deve ser um objeto da classe Livro.")
            return
        self._aluno = aluno
        self._livro = livro

    @property
    def aluno(self):
        return self._aluno

    @property
    def livro(self):
        return self._livro
    @aluno.setter
    def aluno(self, novo_aluno):
        if not isinstance(novo_aluno, Aluno):
            print("O aluno deve ser um objeto da classe Aluno.")
            return
        self._aluno = novo_aluno

    @livro.setter
    def livro(self, novo_livro):
        if not isinstance(novo_livro, Livro):
            print("O livro deve ser um objeto da classe Livro.")
            return
        self._livro = novo_livro

    def realizar_emprestimo(self):
        if self._livro.disponivel:
            self._livro.emprestar()
            print(f'Empréstimo realizado com sucesso.')
            print(f'Aluno: {self._aluno.nome}')
            print(f'Livro: {self._livro.titulo}')
        else:
            print('Não foi possível realizar o empréstimo.')
            print('Livro indisponível.')

    def devolver_livro(self):
            if not self._livro.disponivel:
                self._livro.devolver()
                print(f'Livro devolvido com sucesso.')
                print(f'Aluno: {self._aluno.nome}')
                print(f'Livro: {self._livro.titulo}')
            else:
                print('Não foi possível realizar a devolução.\n\nO livro já está disponível.')

    def informacoes(self):
        print(f'\n=====EMPRÉSTIMO=====\nAluno:{self._aluno.nome}')
        print(f'Livro:{self._livro.titulo}\nStatus:',end=" ")
        if self._livro.disponivel:
            print('Disponivel\n')
        else:
            print('Emprestado\n')

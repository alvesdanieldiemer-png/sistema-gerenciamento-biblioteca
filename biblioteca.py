from livro import Livro
class Biblioteca:
    def __init__(self, nome):
        self._nome = nome
        self._livros = []

    @property 
    def nome(self):
        return self._nome

    @property
    def livros(self):
        return self._livros 

    @nome.setter
    def nome(self, novo_nome): 
        if not isinstance(novo_nome, str):
            print('O nome precisa ser uma String')
            return
        if len(novo_nome)<3:
            print('O nome precisa ter no minimo 3 caracteres')
            return 
        self._nome = novo_nome

    def adicionar_livro(self, livro): 
        if isinstance(livro, Livro):
            print('Livro adicionado com sucesso.')
            self._livros.append(livro)
        else:
            print('O objeto informado não é um Livro.')

    def listar_livros(self):
        for livro in self._livros:
            livro.informacoes()

    def buscar_livro(self, titulo):
        for livro in self._livros:
            if livro.titulo == titulo:
                livro.informacoes()
                break
        else:
            print('Livro não encontrado')

    def remover_livro(self, titulo):
        for livro in self._livros:
            if livro.titulo == titulo:
                self._livros.remove(livro)
                break
        else:
            print('Livro não encontrado')



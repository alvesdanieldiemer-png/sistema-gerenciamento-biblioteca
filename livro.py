class Livro:
    def __init__(self, titulo, autor):
        self._titulo = titulo
        self._autor = autor
        self.disponivel = True

    @property 
    def titulo(self):
        return self._titulo

    @property 
    def autor(self):
        return self._autor

    @property 
    def disponivel(self):
        return self._disponivel

    @titulo.setter
    def titulo(self, novo_titulo):
        if not isinstance(novo_titulo, str):
            print('O titulo precisa ser uma String')
            return
        if len(novo_titulo)<3:
            print('O titulo precisa ter no minimo 3 caracteres')
            return 
        self._titulo = novo_titulo

    @autor.setter
    def autor(self, novo_autor):
        if not isinstance(novo_autor, str):
            print('O autor precisa ser uma String')
            return
        if len(novo_autor)<3:
            print('O autor precisa ter no minimo 3 caracteres')
            return 
        self._autor = novo_autor

    @disponivel.setter
    def disponivel(self, novo_disponivel):
        if not isinstance(novo_disponivel, bool):
            print('A informação de disponibilidade precisa ser um booleano')
            return
        self._disponivel = novo_disponivel

    def emprestar(self):
        if self._disponivel:
            print('Livro emprestado com sucesso')
            self._disponivel = False
        else: 
            print('Livro indisponivel para imprestimo')

    def devolver(self):
        if self._disponivel == False:
            print('Livro devolvido com sucesso')
            self._disponivel = True
        else: 
            print('Livro já esta disponivel para imprestimo')

    def informacoes(self):
        if self._disponivel:
            print(f'\nTitulo: {self._titulo}\nAutor: {self._autor}\nStatus: Disponivel')
        else:
            print(f'\nTitulo: {self._titulo}\nAutor: {self._autor}\nStatus: Emprestado') 




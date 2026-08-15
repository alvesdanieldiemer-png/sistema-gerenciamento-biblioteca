from pessoa import Pessoa

class Bibliotecario(Pessoa):
    def __init__(self, nome,idade, cargo):
        super().__init__(nome, idade)
        self._cargo = cargo 

    @property 
    def cargo(self):
        return self._cargo

    @cargo.setter
    def cargo(self, novo_cargo):
        if not isinstance(novo_cargo, str):
            print('O cargo precisa ser uma String')
            return
        if len(novo_cargo)<4:
            print('O cargo deve possuir no minimo 4 caracteres')
            return
        self._cargo = novo_cargo

    def apresentar(self):
        print(f'Bibliotecario\n\nNome: {self.nome}\nIdade: {self.idade}\nCargo: {self.cargo}')

    def falar(self):
        print('O bibliotecário está organizando os livros')
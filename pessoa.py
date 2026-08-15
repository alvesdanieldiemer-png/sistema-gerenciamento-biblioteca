class Pessoa:
    def __init__(self, nome, idade):
        self._nome = nome
        self._idade = idade 

    @property
    def nome(self):
        return self._nome

    @property
    def idade(self):
        return self._idade

    @nome.setter
    def nome(self, novo_nome):
        if not isinstance(novo_nome, str):
            print('O nome precisa ser uma String')
            return
        if len(novo_nome)<3:
            print('O nome precisa ter no minimo 3 caracteres')
            return 
        self._nome = novo_nome
        
    @idade.setter
    def idade(self, nova_idade):
        if not isinstance(nova_idade, int):
            print('A idade precisa ser um valor inteiro')
            return
        if nova_idade<=0:
            print('A idade precisa ser maior que zero')
            return 
        self._idade = nova_idade

    def apresentar(self):
        print(f'Nome: {self.nome}\nIdade: {self.idade}')

    def falar(self):
        print('A pessoa esta falando')





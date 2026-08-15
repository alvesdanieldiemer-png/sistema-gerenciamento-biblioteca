from pessoa import Pessoa

class Aluno(Pessoa):
    def __init__(self, nome, idade, matricula):
        super().__init__(nome, idade)
        self._matricula = matricula
        
    @property
    def matricula(self):
        return self._matricula

    @matricula.setter
    def matricula(self, nova_matricula):
        if not isinstance(nova_matricula, str):
            print('A matricula precisa ser uma String')
            return
        if len(nova_matricula) != 8:
            print('A matricula precisa conter 8 caracteres')
            return 
        self._matricula = nova_matricula

    def apresentar(self):
        print(f'Aluno\n\nNome: {self.nome}\nIdade: {self.idade}\nMatrícula: {self.matricula}')

    def falar(self):
        print('O aluno está estudando')
class Pessoa:
    def __init__(self,nome,cpf,idade,contato,endereco):
        self.nome=nome
        self.cpf=cpf
        self.idade=idade
        self.contato=contato
        self.endereco=endereco
    
class Professor(Pessoa):
    def __init__(self, nome, cpf, idade, contato, endereco,especialidade):
        super().__init__(nome, cpf, idade, contato, endereco)
        self.especialidade=especialidade

class Aluno(Pessoa):
    def __init__(self, nome, cpf, idade, contato, endereco,matricula,esporte):
        super().__init__(nome, cpf, idade, contato, endereco)
        self.matricula=matricula
        self.esporte=esporte
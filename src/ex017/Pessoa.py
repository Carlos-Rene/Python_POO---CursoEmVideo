from abc import ABC, abstractmethod
from datetime import date

class Pessoa(ABC):
    '''Classe Pessoa: serve de referência para a classe Aluno
    Atributos: _nome, _nascimento e @idade (idade validável)'''

    @abstractmethod
    def __init__(self, nome, nascimento = None):
        self._nome: str = nome
        self._nascimento: int = None

        self.nascimento: int = nascimento

    @property
    def nascimento(self):
        return self._nascimento

    @nascimento.setter
    def nascimento(self, ano:int):
        if 1900 <= ano <= date.today().year: 
            self._nascimento = ano

    #idade validavel
    @property
    def idade(self):
        self._idade = date.today().year - self.nascimento
        return self._idade

    @idade.setter
    def idade(self, idade:int):
        raise PermissionError("Você não pode alterar a idade. Mude o ano de nascimento")

        
class Aluno(Pessoa):
    '''Classe Aluno: Herda de Pessoa o nome, nascimento e idade
    Atributos: cursos_oficiais, _curso e @curso (setter para alterar o curso)
    Método: add_curso(nome)'''
    
    cursos_oficiais = ["ENG", "ADS", "MED"]

    def __init__(self, nome, nascimento = None, curso = None):
        super().__init__(nome, nascimento)
        self._curso = None

        self.curso = curso

    #informaçoes do objeto
    def __str__(self):
        return f"{self._nome} nasceu no ano de {self._nascimento} e cursa {self._curso}"
            
    @property
    def curso(self):
        return self._curso
        
    #curso validavel
    @curso.setter
    def curso(self, nome_curso):
        if nome_curso is None:
            self._curso = None
        elif nome_curso.upper() in self.cursos_oficiais:
            self._curso = nome_curso
        else:
            raise ValueError(f"O Curso de {nome_curso} não está na lista de cursos oficiais.")

    #adicionar curso na lista
    def add_curso(self, nome : str):
        if nome.upper() in self.cursos_oficiais:
            raise ValueError(f"O curso de {nome} já existe")
        else:
            self.cursos_oficiais.append(nome.upper())
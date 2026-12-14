from abc import ABC, abstractmethod


class Funcionario(ABC):

    def __init__(self, nome, salario:float = 1_621):
        self.nome:str = nome
        self.__salario:float = salario

    @property
    def salario(self):
        return self.__salario

    @salario.setter
    def salario(self, valor:float):
        if valor < 0 or valor < self.salario:
            raise ValueError(f"Você não pode reduzir o salário de um funcionário.")
        else:
            self.__salario = valor

    @abstractmethod
    def calcular_bonus(self):
        pass

    def __str__(self):
        return f"{self.nome} ganha R${self.salario} e por ser {type(self).__name__}"


class Gerente(Funcionario):
    # 15% bonus
    def calcular_bonus(self):
        return self.salario * 0.15


class Desinger(Funcionario):
    # 8% bonus
    def calcular_bonus(self):
        return self.salario * 0.08


class Desenvolvedor(Funcionario):
    # 10% bonus
    def calcular_bonus(self):
        return self.salario * 0.1

class Faxineira:
    # 5% bonus
    def calcular_bonus(self):
        if 5 > 2:
            return True        

class Cachorro:
    def emitir_som(self):
        print("AU AU")


#DuckTyping
# se Gerente, Desinger e Desenvolvedor tem os mesmos metodos e Cachorro nao tem esse metodo, entao ele não é um "Funcionario"
# é preciso entao aparecer um atribbuteError na vez de Cachorro
# IDEIA DO DUCK TYPING: PERMITE UTILIZAR OBJETOS DE CLASSES DIFERENTES DESDE QUE POSSUAM MÉTODOS(FUNÇÃO) E COMPORTAMENTOS ESPERADOS PELA OPERAÇÃO, INDEPENDENTEMENTE DE SUA HERANÇA"
def exibir_funcionario(objeto):
    print(objeto)
    print("Bônus de:", objeto.calcular_bonus())  
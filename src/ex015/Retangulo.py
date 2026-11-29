class Retangulo:
    
    def __init__(self, base = 1, altura = 1):
        self._base = None
        self._altura = None
        self._area = None

        self.base = base
        self.altura = altura

    @property
    def base(self):
        return self._base

    @base.setter
    def base(self, num):
        
        if not isinstance(num, float) and not isinstance(num, int):
            raise TypeError("O tipo de valor da base informado não é válido")
        if num < 0:
            raise ValueError("Valor da base inválido")
        else:
            self._base = num

    @property
    def altura(self):
        return self._altura

    @altura.setter
    def altura(self, num):

        if not isinstance(num, float) and not isinstance(num, int):
            raise TypeError("O tipo de valor da altura informado não é válido")
        if num < 0:
            raise ValueError("Valor da altura está inválido")
        else:
            self._altura = num

    @property
    def area(self):
        self._area = self._base * self._altura 
        
        return self._area

    @area.setter
    def area(self):
        raise ValueError("é proibido informar os valores da área desse jeito")      

    @property
    def medidas(self):

        imprimir = (
            f"Base = {self._base}\n"
            f"Altura = {self._altura}\n"
            f"Area = {self._area}"
        )

        return imprimir

    # logica para medidas ser uma tupla e receber dois valores
    @medidas.setter
    def medidas(self, valores:tuple):
        # len(tupla) != 2
        # >>> ERRO! 
        if not isinstance(valores, tuple):
            raise TypeError(f"As medidas devem ser informadas dentro de uma tupla")
        if len(valores) != 2:
            raise SyntaxError("Informe uma tupla com apenas dois valores numéricos")

        if isinstance(valores[0], float) or isinstance(valores[0], int):
                self.base = valores[0]
        else:
            raise TypeError("O tipo da base é inválido")
        if isinstance(valores[1], float) or isinstance(valores[1], int):
                self.altura = valores[1]
        else:
            raise TypeError("O tipo da altura é inválido")
        

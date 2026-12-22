from abc import ABC, abstractmethod
from babel import numbers

class Pagamento(ABC):

    def __init__(self):
        self._valor = None
        
    @property
    def valor(self):
        return self._valor

    @valor.setter
    def valor(self, valor:float):
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise ValueError("O valor informado não é do tipo número.")
        elif valor < 0:
            raise ValueError("O valor informado é negativo.")

        self._valor = valor

    @property
    def fvalor(self):
        return f"{numbers.format_currency(number=self._valor, currency= 'BRL', locale='pt_BR')}"

    @abstractmethod
    def pagar(self):
        pass


class Pix(Pagamento):

    def pagar(self):
        print(f"Pagamento CONFIRMADO de {self.fvalor} via Pix")


class Boleto(Pagamento):

    def pagar(self):
        print(f"Pagamento CONFIRMADO de {self.fvalor} via Boleto")


class CartaoCredito(Pagamento):

    def pagar(self):
        print(f"Pagamento CONFIRMADO de {self.fvalor} via Cartão de Crédito")


#Duck Typing por implementação baseado em polimorfismo por herança
def finalizar_compra(tipo_pag: Pagamento, valor : float):
    tipo_pag.valor = valor
    tipo_pag.pagar()
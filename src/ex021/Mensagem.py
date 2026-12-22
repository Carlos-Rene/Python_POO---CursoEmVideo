from abc import ABC
from rich.panel import Panel
from rich import print

class Mensagem(ABC):

    def __init__(self, msg:str, tipo= "aviso", icone = ":speech_balloon:"):
        self._mensagem = msg
        self._tipo = tipo
        self._icone = icone


    def mostrar(self):
        msg = Panel(self._mensagem, title=f"{self._icone} {self._tipo.upper()} {self._icone}", style="#000000 on #fffc1b", width=50)
        print(msg)


class Erro(Mensagem):

    def __init__(self, msg):
        super().__init__(msg, "erro", ":x:")

    def mostrar(self):
        msg = Panel(self._mensagem, title=f"{self._icone} {self._tipo.upper()} {self._icone}", style="#B31B1B on #B31B1B", width=50)
        print(msg)


class Alerta(Mensagem):

    def __init__(self, msg):
        super().__init__(msg, "alerta", ":warning:")

    def mostrar(self):
        msg = Panel(self._mensagem, title=f"{self._icone} {self._tipo.upper()} {self._icone}", style="#E9EC11", width=50)
        print(msg)
from abc import ABC, abstractmethod
import re

class Validador(ABC):

    @abstractmethod
    def validar(self):
        pass


class Usuario(Validador):

    def validar(self, valor:str) -> bool:
        # --- MODO TRADICIONAL ---

        # valido = "SIM"

        # if 5 <= len(valor) <= 20:
        #     for l in valor:
        #         if l.islower() or l.isnumeric() or l == "_":
        #             continue
        #         else:
        #             valido = "NÃO"
        #             break
        # else:
        #     valido = "NÃO"

        # print(f"Valor: {valor} é válido? {valido}")

        # --- REGEX ---

        regex = r"^[a-z0-9_]{5,20}$"
        if re.fullmatch(regex, valor):
            return True
        else:
            return False


class Email(Validador):

    def validar(self, valor:str) -> bool:
        regex = r"^[a-z0-9._%+-]+@[a-z0-9._]+\.[a-z0-9]{2,}$"
        if re.fullmatch(regex, valor):
            return True
        else:
            return False


class Senha(Validador):

    def validar(self, valor:str) -> bool:
        # REGEX
        regex = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@!#$%?]).{8,}$"
        if re.fullmatch(regex, valor):
            return True
        else:
            return False


def validar_dado(obj: Validador, valor: str):
    res = obj.validar(valor)

    print(f"Valor: {valor} é válido: {'SIM' if res else 'NÃO'}")
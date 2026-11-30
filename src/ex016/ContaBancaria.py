from hashlib import sha256

class ContaBancaria:

    # inicialização dos atributos do objeto
    def __init__(self, id, nome, saldo, chave = None):

        self._id: int = id
        self._titular: str = nome
        self.__saldo: float = saldo

        if chave is None:
            self.__hash = self.pede_senha()
        else:
            self.__hash = sha256(chave.encode("utf-8")).hexdigest()

    #centralização da autentificação
    def validar_senha(self, chave:str = None):

        if chave is None:
            senha = self.pede_senha()
            return senha == self.__hash

        return sha256(chave.encode("utf-8")).hexdigest() == self.__hash

    #solicitação e transformação da senha
    def pede_senha(self):
        import pwinput

        senha = pwinput.pwinput(prompt="Senha: ")

        return sha256(senha.encode("utf-8")).hexdigest()

    #propriedade para acessar e modificar o titular
    @property
    def nome(self):
        return self._titular

    @nome.setter
    def nome(self, nome):

        senha_validada = self.validar_senha()

        if senha_validada:
            self._titular = nome

    #operação de depósito
    def depositar(self, valor):

        if valor > 0:
            self.__saldo += valor
            print(f"Depósito de {valor}R$ sucedido")
        elif valor < 0:
            raise ValueError("Depósito NEGADO! Valor negativo não é aceito.")
        else:
            raise TypeError("Tipo do valor é errado.")
    
    #operação de saque
    def sacar(self, valor: float, chave: str = None):

        if chave is None:
            senha_verificada = self.validar_senha()
        else:
            senha_verificada = self.validar_senha(chave)

        if senha_verificada:
            if valor > self.__saldo:
                print("SAQUE NEGADO! Saque insuficiente")
            else:
                self.__saldo -= valor

    # apresentação das informações 
    def status(self):

        print(
            f"A conta do id {self._id} do titular {self._titular} "
            f"tem {self.__saldo}R$ de saldo "
        )

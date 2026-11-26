from rich import print

class Diario():

    def __init__(self, senha = "#CeV"):

        self.__segredos = list()
        self.__senha = senha.strip()

    def escrever(self, msg):
        if isinstance(msg, str) and len(msg) > 0:
            self.__segredos.append(msg.strip())

    def ler(self, senha = None):
        
        if senha == self.__senha:
            print("[green]Diário LIBERADO![/]")

            for segredo in self.__segredos:
                print(f"- {segredo}")
        else:
            raise PermissionError("[red]Senha inválida! Você não pode ler meu diário![/]")
        
    @property
    def senha(self):

        raise PermissionError("Ninguém tem permissão de ver a senha")

    @senha.setter
    def senha(self, nova_senha):

        senha_anterior = input("Informe a senha anterior para atualizar: ")

        if senha_anterior == self.__senha:
            self.__senha = nova_senha
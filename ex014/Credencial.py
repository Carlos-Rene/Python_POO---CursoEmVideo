import hashlib

class Credencial:
     
    def __init__(self):
        self.__hash = None

    def validar(self, senha):
        senha_usuario = hashlib.sha256(senha.encode('utf-8')).hexdigest()

        if senha_usuario == self.__hash:
            return True
        
        return False

    @property
    def senha(self):
        return self.__hash

    @senha.setter
    def senha(self, senha):
        #criar um objeto hash do tipo 256
        if len(senha) > 0:
            self.__hash = hashlib.sha256(senha.encode('utf-8')).hexdigest()
        else: 
            raise KeyboardInterrupt("Não é permitido senha com 0 caracteres")

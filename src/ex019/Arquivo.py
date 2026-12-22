from abc import ABC, abstractmethod

class Arquivo(ABC):

    def __init__(self, nome:str, ext:str = None, tam:int = 0):
        self.nome = nome
        self._extensao = None # formato 
        self.tamanho = tam

        self.extensao = ext

    @property
    def extensao(self):
        return self._extensao

    @extensao.setter
    def extensao(self, ext:str):
        formatos = ['pdf', 'doc', 'docx', 'psd']
        ext = ext.lower().strip()

        if ext in formatos:
            self._extensao = ext
        else:
            raise ValueError('O arquivo está em um formato não suportado')
        
    @property
    def nome_completo(self):
        return f"'{self.nome}.{self._extensao}'({self.tamanho/1_000_000}MB)"
    
    @abstractmethod
    def abrir(self):
        pass


class DOC(Arquivo):

    def __init__(self, nome, ext='doc', tam = 0):
        super().__init__(nome, ext, tam)

    def abrir(self):
        print(f"Abrindo o arquivo {self.nome_completo} no Microsoft Word")


class PDF(Arquivo):
    def __init__(self, nome, ext='pdf', tam = 0):
        super().__init__(nome, ext, tam)

    def abrir(self):
        print(f"Abrindo o arquivo {self.nome_completo} no Adobe Reader")


class PSD(Arquivo):

    def __init__(self, nome, ext='psd', tam = 0):
        super().__init__(nome, ext, tam)

    def abrir(self):
        print(f"Abrindo o arquivo {self.nome_completo} no PhotoShop")


#Duck Typing
def abrir_arquivo(arquivo):
   arquivo.abrir()
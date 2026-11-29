from Credencial import *
from rich import inspect

def main():
    
    c = Credencial()
    c.senha = "Teste"
    print(c.validar("Teste "))

    #inspect(c, private=True, methods=True)


if __name__ == "__main__":
    main()
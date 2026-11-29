from ContaBancaria import *
from rich import inspect

def main():

    cc = ContaBancaria(000, "teste", 500, "123")
    cc.nome = "teste2"
    cc.status()

    #inspect(cc, private=True, methods=True)

if __name__ == "__main__":
    main()
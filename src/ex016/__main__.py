from ContaBancaria import *
from rich import inspect

def main():

    cc = ContaBancaria(000, "teste", 500)
    #cc.nome = "teste2"
    #cc.status()

    inspect(cc, all=True)

if __name__ == "__main__":
    main()
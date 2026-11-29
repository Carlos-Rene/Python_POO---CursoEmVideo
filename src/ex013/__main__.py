from rich import inspect, print
from Diario import *

def main():

    d = Diario("Gafanhoto")

    try:
        d.escrever("Olá, mundo!")
        d.escrever("Estou programando em Python.")
        d.ler("Gafanhoto")
    except Exception as error:
        print(f"{error}")

    #inspect(d, methods=True, private=True)
    
if __name__ == "__main__":
    main()
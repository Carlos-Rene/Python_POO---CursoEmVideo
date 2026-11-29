from rich import inspect

from Retangulo import *

def main():
    
    r = Retangulo()
    r.base = 10
    r.altura = 5
    r.medidas = (5, 10)

    #inspect(r, private=True, methods=True)
    print(r.medidas)

if __name__ == "__main__":
    main()
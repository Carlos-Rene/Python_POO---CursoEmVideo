from Carrinho import *

def main():
    p1 = Produto("Caderno", 30)
    p2 = Produto("Joao", 30)
    c1 = Carrinho()

    c1 = c1 + p1 + p2
        
    print(c1)

if __name__ == "__main__":
    main()
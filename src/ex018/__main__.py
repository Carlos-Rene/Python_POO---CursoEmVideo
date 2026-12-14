from Funcionario import *

def main():
    funcionarios = [
        Desenvolvedor("Ana", 1_500),
        Desinger("Maria", 2_000),
        Gerente("Joao", 20_000),
        Desenvolvedor("Carlos", 5_000),
        Cachorro(),
        Faxineira()        
    ]

    for f in funcionarios:
        try:
            exibir_funcionario(f)
        except AttributeError as err:
            print('error:', err)

if __name__ == "__main__":
    main()
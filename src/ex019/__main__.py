from Arquivo import *

def main():
    a1 = PDF('prova', tam=550_000)
    a2 = DOC('contrato', tam=1_200_000)
    a3 = PSD('foto', tam=200_000)

    abrir_arquivo(a1)
    abrir_arquivo(a2)
    abrir_arquivo(a3)

if __name__ == "__main__":
    main()
from Usuario import *

def main():
    u = [
        Usuario("Maria", "maria@gmail.com"),
        Usuario("João", "joao@gmail.com")
    ]

    a = [
        Aluno('carlos', 'ENGS', '4ª período'),
        Aluno('joana', 'ADS', '2ª período')
    ]

    exportar_dados(JSON(), u)
    exportar_dados(XML(), a)

if __name__ == "__main__":
    main()
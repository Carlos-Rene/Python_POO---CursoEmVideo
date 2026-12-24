from Validador import *

def main():
    validar_dado(Usuario(), valor="carlos_123")
    validar_dado(Email(), valor="carlos123@gmail.com")
    validar_dado(Senha(), valor="#CursoEmVideo1")

if __name__ == "__main__":
    main()
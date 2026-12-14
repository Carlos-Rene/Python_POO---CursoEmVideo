from Pessoa import *

def main():

    a1 = Aluno("teste", 1999)
    a1.add_curso('moda')

    a2 = Aluno("teste2", 9999)
    a2.add_curso('moda')
    print(a2.cursos_oficiais)
    
if __name__ == "__main__":
    main()

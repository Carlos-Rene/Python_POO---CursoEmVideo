import sqlite3
from pathlib import Path
from datetime import date

busca = input("Quem você está procurando? ").strip()
caminho = Path(__file__).resolve().parent / "meubanco.db"

try:
    with sqlite3.connect(caminho) as conexao:
        conexao.row_factory = sqlite3.Row
        cursor = conexao.cursor()

        cursor.execute(
            "SELECT * FROM amigos WHERE nome LIKE ?",
            (f"%{busca}%",)
        )

        total = 0

        for total, amigo in enumerate(cursor, start=1):
            try:
                nasc = amigo['nascimento']
                data = date.fromisoformat(str(nasc))

                hoje = date.today()
                idade = hoje.year - data.year

                if (hoje.month, hoje.day) < (data.month, data.day):
                    idade -= 1

                print(
                    f"{amigo['nome']} nasceu em "
                    f"{data:%d/%m/%Y} e tem {idade} anos"
                )

            except (ValueError, AttributeError, TypeError):
                print(
                    f"{nasc} é uma data inválida"
                )

        print('-' * 50)

        if total == 0:
            print(f"Não encontrei ninguém com o nome {busca}")
        else:
            print(
                f"Ao todo encontrei {total} "
                f"{'amigos' if total > 1 else 'amigo'} com '{busca}'"
            )

except sqlite3.Error as error:
    print(f"Erro no banco de dados: {error}")

except Exception as err:
    print("Algo deu errado:", err)

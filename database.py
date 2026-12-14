
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "instance" / "flowdetail.db"


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    return connection


def init_db():
    connection = get_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS servicos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                descricao TEXT NOT NULL
                    CHECK (length(trim(descricao)) BETWEEN 1 AND 150),
                preco_centavos INTEGER NOT NULL
                    CHECK (preco_centavos >= 0),
                duracao_minutos INTEGER NOT NULL
                    CHECK (duracao_minutos > 0)
            )
        """)

        connection.commit()

    finally:
        connection.close()


if __name__ == "__main__":
    init_db()
    print("Banco de dados inicializado com sucesso.")

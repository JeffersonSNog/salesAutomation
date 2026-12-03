import random
import sqlite3
from contextlib import closing
from datetime import date, timedelta

from config import DB_PATH

PRODUTOS = [
    ("Teclado", 150.00),
    ("Mouse", 80.00),
    ("Monitor", 900.00),
    ("Headset", 220.00),
    ("Webcam", 180.00),
]
VENDEDORES = ["Ana", "Bruno", "Carla"]
DIAS = 90


def create_table(conn):
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS vendas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data TEXT NOT NULL,
            produto TEXT NOT NULL,
            vendedor TEXT NOT NULL,
            quantidade INTEGER NOT NULL,
            preco_unitario REAL NOT NULL
        )
        """
    )


def generate_sales():
    rng = random.Random(42)
    vendas = []
    for dias_atras in range(DIAS, 0, -1):
        data = (date.today() - timedelta(days=dias_atras)).isoformat()
        for _ in range(rng.randint(1, 5)):
            produto, preco = rng.choice(PRODUTOS)
            vendas.append((data, produto, rng.choice(VENDEDORES), rng.randint(1, 4), preco))
    return vendas


def seed():
    with closing(sqlite3.connect(DB_PATH)) as conn, conn:
        create_table(conn)
        total = conn.execute("SELECT COUNT(*) FROM vendas").fetchone()[0]
        if total:
            print(f"Banco já tem {total} vendas, nada foi inserido.")
            return
        vendas = generate_sales()
        conn.executemany(
            "INSERT INTO vendas (data, produto, vendedor, quantidade, preco_unitario) "
            "VALUES (?, ?, ?, ?, ?)",
            vendas,
        )
        print(f"{len(vendas)} vendas de exemplo inseridas.")


if __name__ == "__main__":
    seed()

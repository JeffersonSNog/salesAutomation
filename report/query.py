import sqlite3
from contextlib import closing

import pandas as pd

from config import DB_PATH


def get_sales(inicio, fim):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        return pd.read_sql_query(
            """
            SELECT id, data, produto, vendedor, quantidade, preco_unitario,
                   quantidade * preco_unitario AS total
            FROM vendas
            WHERE data BETWEEN ? AND ?
            ORDER BY data, id
            """,
            conn,
            params=(inicio.isoformat(), fim.isoformat()),
            parse_dates=["data"],
        )


def group_sales(df, coluna):
    return (
        df.groupby(coluna, as_index=False)[["quantidade", "total"]]
        .sum()
        .sort_values("total", ascending=False)
    )


def get_summary(df):
    return pd.DataFrame(
        {
            "indicador": ["Faturamento", "Número de vendas", "Itens vendidos", "Ticket médio"],
            "valor": [df["total"].sum(), len(df), df["quantidade"].sum(), df["total"].mean()],
        }
    )

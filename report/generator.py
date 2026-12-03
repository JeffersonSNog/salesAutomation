import pandas as pd

from config import OUTPUT_DIR
from report.query import get_summary, group_sales
from report.templates.styles import apply_styles


def generate_report(df, inicio, fim):
    OUTPUT_DIR.mkdir(exist_ok=True)
    caminho = OUTPUT_DIR / f"relatorio_vendas_{inicio}_{fim}.xlsx"
    abas = {
        "Resumo": get_summary(df),
        "Por Produto": group_sales(df, "produto"),
        "Por Vendedor": group_sales(df, "vendedor"),
        "Vendas": df,
    }
    with pd.ExcelWriter(caminho, engine="openpyxl") as writer:
        for nome, dados in abas.items():
            dados.to_excel(writer, sheet_name=nome, index=False)
            apply_styles(writer.sheets[nome])
    return caminho

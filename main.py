from datetime import date, timedelta

from config import REPORT_DAYS
from email_sender import send_report
from report.generator import generate_report
from report.query import get_sales


def run():
    fim = date.today() - timedelta(days=1)
    inicio = fim - timedelta(days=REPORT_DAYS - 1)
    df = get_sales(inicio, fim)
    if df.empty:
        print(f"Nenhuma venda entre {inicio} e {fim}, relatório não enviado.")
        return
    caminho = generate_report(df, inicio, fim)
    print(f"Relatório gerado: {caminho.name}")
    send_report(caminho, inicio, fim)
    print("E-mail enviado.")


if __name__ == "__main__":
    run()

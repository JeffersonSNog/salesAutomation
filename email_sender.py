import smtplib
import ssl
from email.message import EmailMessage

import config


def build_message(caminho, inicio, fim):
    msg = EmailMessage()
    msg["Subject"] = f"Relatório de vendas - {inicio:%d/%m/%Y} a {fim:%d/%m/%Y}"
    msg["From"] = config.EMAIL_FROM
    msg["To"] = ", ".join(config.EMAIL_TO)
    msg.set_content("Olá,\n\nSegue em anexo o relatório de vendas do período.\n")
    msg.add_attachment(
        caminho.read_bytes(),
        maintype="application",
        subtype="vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        filename=caminho.name,
    )
    return msg


def send_report(caminho, inicio, fim):
    if not (config.SMTP_HOST and config.EMAIL_FROM and config.EMAIL_TO):
        raise ValueError("Configure SMTP_HOST, EMAIL_FROM e EMAIL_TO no arquivo .env")
    msg = build_message(caminho, inicio, fim)
    with smtplib.SMTP(config.SMTP_HOST, config.SMTP_PORT, timeout=30) as smtp:
        if config.SMTP_USE_TLS:
            smtp.starttls(context=ssl.create_default_context())
        if config.SMTP_USER:
            smtp.login(config.SMTP_USER, config.SMTP_PASSWORD)
        smtp.send_message(msg)

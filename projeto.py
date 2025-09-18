from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
import config_sendgrid

def enviar_email_sendgrid(assunto, conteudo):
    message = Mail(
        from_email=config_sendgrid.SENDGRID_FROM_EMAIL,
        to_emails=config_sendgrid.SENDGRID_TO_EMAIL,
        subject=assunto,
        plain_text_content=conteudo
    )
    try:
        sg = SendGridAPIClient(config_sendgrid.SENDGRID_API_KEY)
        response = sg.send(message)
        print("E-mail enviado com sucesso! (status:", response.status_code, ")")
    except Exception as e:
        print("Erro ao enviar e-mail:", e)
import json
import os

TAREFAS_ARQUIVO = "tarefas.json"

def carregar_tarefas():
    if os.path.exists(TAREFAS_ARQUIVO):
        with open(TAREFAS_ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

"""
Este arquivo foi migrado!
Use o arquivo main.py para executar o programa.
As funções estão agora em tarefas.py e email_utils.py.
"""
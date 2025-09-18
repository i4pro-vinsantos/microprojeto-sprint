import config_sendgrid
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail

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

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import datetime
from dotenv import load_dotenv
import os

load_dotenv()

#configurações SMTP
SMTP_SERVER = os.getenv('SMTP_SERVER', 'smtp.gmail.com') #usarsmtp.outlook.com para ambientes comuns que não são corporativos e smtp.office365.com para ambientes corporativos, ambos usando a porta 587
SMTP_PORT = int(os.getenv('SMTP_PORT', 587))
REMETENTE = os.getenv('EMAIL_REMETENTE') #informações confidenciais ficam no .env, tenha boas práticas
SENHA = os.getenv('EMAIL_SENHA')
DESTINATARIO = os.getenv('EMAIL_DESTINATARIO')


def ler_mensagem_do_dia(caminho="mensagens.txt"):
    with open(caminho, "r", encoding="utf-8") as arquivo:
        mensagens = arquivo.readlines()
    
    # pega o dia do ano e usa o resto da divisão pelo total de mensagens
    dia = datetime.datetime.now().timetuple().tm_yday
    indice = (dia - 1) % len(mensagens)
    
    return mensagens[indice].strip()

def enviar_email(destinatario, assunto, corpo):
    msg = MIMEMultipart()
    msg["From"] = REMETENTE
    msg["To"] = DESTINATARIO
    msg["Subject"] = assunto

    msg.attach(MIMEText(corpo, "plain"))

#se quiser usar a propria maquina é so mudar o smtp aqui para gmail, office365 ou outlook e usar a porta 587, lembrando de configurar o email para permitir acesso de apps menos seguros
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.ehlo()
        server.starttls()
        server.login(REMETENTE, SENHA)
        server.sendmail(REMETENTE, DESTINATARIO, msg.as_string())
    print("E-mail enviado com sucesso!")

#se quiser usar servidor para envio do email automatico.
    # with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
    #     server.ehlo()
    #     server.starttls()
    #     server.login(REMETENTE, SENHA)
    #     server.sendmail(REMETENTE, DESTINATARIO, msg.as_string())
    #     smtplib.SMTP("mail.seudominio.com", 587)   

# Uso:
if __name__ == "__main__":
    mensagem = ler_mensagem_do_dia()
    
    enviar_email(
        destinatario=DESTINATARIO,
        assunto="Bom dia, flor do dia!",
        corpo=mensagem
    )
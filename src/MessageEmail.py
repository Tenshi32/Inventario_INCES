import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

# 1. Crear el contenedor principal
mensaje = MIMEMultipart("mixed")
mensaje["Subject"] = "Reporte mensual de ventas"
mensaje["From"] = "angelleonarmas23@gmail.com"
mensaje["To"] = "div.informatica.aragua@gmail.com"

# 2. Crear una subparte alternativa (texto plano + HTML)
cuerpo = MIMEMultipart("alternative")
texto_plano = MIMEText("Hola, adjunto el reporte mensual de ventas.", "plain", "utf-8")
texto_html = MIMEText(
    "<h1>Reporte mensual</h1><p>Hola, adjunto el <strong>reporte de ventas</strong>.</p>",
    "html",
    "utf-8",
)
cuerpo.attach(texto_plano)
cuerpo.attach(texto_html)

# 4. Enviar mediante SMTP (ejemplo con servidor TLS)
with smtplib.SMTP("smtp.ejemplo.com", 587) as servidor:
    servidor.starttls()
    servidor.login("usuario@ejemplo.com", "tu_contraseña")
    servidor.send_message(mensaje)
import os, smtplib
from email.mime.text import MIMEText

def send_mail(subject: str, body: str, to_addr: str) -> bool:
    host = os.getenv('MAIL_SERVER')
    port = int(os.getenv('MAIL_PORT', '587'))
    use_tls = str(os.getenv('MAIL_USE_TLS', 'true')).lower() in ('1','true','yes')
    username = os.getenv('MAIL_USERNAME')
    password = os.getenv('MAIL_PASSWORD')
    sender = os.getenv('MAIL_DEFAULT_SENDER', username or 'no-reply@example.com')

    if not host or not to_addr:
        # Skip silently if SMTP not configured
        return False

    msg = MIMEText(body, 'plain', 'utf-8')
    msg['Subject'] = subject
    msg['From'] = sender
    msg['To'] = to_addr

    try:
        with smtplib.SMTP(host, port, timeout=10) as server:
            if use_tls:
                server.starttls()
            if username and password:
                server.login(username, password)
            server.sendmail(sender, [to_addr], msg.as_string())
        return True
    except Exception:
        return False

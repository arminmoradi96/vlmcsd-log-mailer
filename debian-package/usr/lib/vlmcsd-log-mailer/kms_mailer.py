#!/usr/bin/env python3
"""Monthly email of the last ten lines of the KMS log."""
import configparser
import logging
import smtplib
import ssl
import sys
from email.message import EmailMessage
from email.utils import format_datetime, make_msgid, formataddr, parseaddr
from datetime import datetime
from pathlib import Path

CONFIG = Path('/etc/vlmcsd-log-mailer/config.ini')

def main():
    logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
    cfg = configparser.ConfigParser(interpolation=None)
    if not cfg.read(CONFIG):
        raise RuntimeError(f'Configuration missing: {CONFIG}')
    logfile = Path(cfg.get('mailer', 'log_file', fallback='/var/log/kms/kms.log'))
    if not logfile.exists():
        body = f'Die Logdatei {logfile} wurde nicht gefunden. / Log file not found: {logfile}'
    else:
        with logfile.open('r', encoding='utf-8', errors='replace') as f:
            from collections import deque
            lines = list(deque(f, maxlen=10))
        body = ''.join(lines) if lines else 'Keine Einträge gefunden. / No entries found.'
        logging.info('Read %d lines from %s', len(lines), logfile)
    msg = EmailMessage()
    msg['Subject'] = 'KMS Log - Letzte 10 Zeilen / Last 10 lines'
    sender_address = parseaddr(cfg['smtp']['from'])[1]
    if not sender_address:
        raise ValueError('Invalid sender email address')
    msg['From'] = formataddr((cfg.get('smtp', 'from_name', fallback=''), sender_address))
    msg['To'] = cfg['smtp']['to']
    msg['Date'] = format_datetime(datetime.now().astimezone())
    msg['Message-ID'] = make_msgid()
    msg['X-Mailer'] = 'VLMCSD-Log-Mailer/1.0.5'
    msg.set_content(body)
    with smtplib.SMTP(cfg['smtp']['server'], cfg.getint('smtp','port'), timeout=30) as smtp:
        smtp.ehlo()
        if cfg.getboolean('smtp', 'starttls', fallback=True):
            smtp.starttls(context=ssl.create_default_context())
            smtp.ehlo()
        if cfg['smtp']['user']:
            smtp.login(cfg['smtp']['user'], cfg['smtp']['password'])
        smtp.send_message(msg)
    logging.info('Email sent to %s', cfg['smtp']['to'])

if __name__ == '__main__':
    try:
        main()
    except Exception:
        logging.exception('VLMCSD log mailer failed')
        sys.exit(1)

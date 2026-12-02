# VLMCSD Log Mailer

Die letzten zehn Zeilen eines KMS-Protokolls monatlich per SMTP verschicken.

**Version:** 1.0.5  
**System:** Debian 13 (trixie), Python 3, systemd, debconf  
**Status:** Quellcode aus dem zuletzt getesteten Debian-Paket rekonstruiert; auf GitHub veröffentlicht, nicht live getestet.

## Funktionen

- Python 3 und SMTP-Versand mit optionalem STARTTLS
- `Date`- und `Message-ID`-Header sowie konfigurierbarer Absendername
- Automatisierung über `kms_mailer.timer` und `kms_mailer.service`
- Konfiguration über Debian debconf (`dpkg-reconfigure vlmcsd-log-mailer`)

## Download und Installation

Fertiges Paket: [vlmcsd-log-mailer_1.0.5_all.deb](https://github.com/arminmoradi96/vlmcsd-log-mailer/releases/download/v1.0.5/vlmcsd-log-mailer_1.0.5_all.deb) aus dem [Release v1.0.5](https://github.com/arminmoradi96/vlmcsd-log-mailer/releases/tag/v1.0.5). Alle Versionen: [Releases](https://github.com/arminmoradi96/vlmcsd-log-mailer/releases).

```bash
wget https://github.com/arminmoradi96/vlmcsd-log-mailer/releases/download/v1.0.5/vlmcsd-log-mailer_1.0.5_all.deb
sudo apt install ./vlmcsd-log-mailer_1.0.5_all.deb
```

## Paket bauen

```bash
bash build-deb.sh
sudo apt install ./dist/vlmcsd-log-mailer_1.0.5_all.deb
```

Zum erneuten Einrichten:

```bash
sudo DEBIAN_FRONTEND=readline dpkg-reconfigure -plow vlmcsd-log-mailer
```

Testlauf und Protokoll:

```bash
sudo systemctl start kms_mailer.service
sudo journalctl -u kms_mailer.service -n 50 --no-pager -l
```

## Hinweise zu Rechten und Datenschutz

- Wird bei der Einrichtung ein anderer Benutzer als root gewählt, gehört die Konfiguration `root:<Gruppe des Benutzers>` mit Modus 640, damit der Dienst sie lesen kann.
- Der STARTTLS-Versand prüft das Serverzertifikat.
- KMS-Protokolle enthalten in der Regel IP-Adressen und Rechnernamen der Clients. Das sind personenbezogene Daten; Empfänger und Aufbewahrung entsprechend wählen.

## Quellcode

- `debian-package/usr/lib/`: Python-Anwendung
- `debian-package/usr/lib/systemd/system/`: systemd-Units
- `debian-package/DEBIAN/`: Paket-Metadaten und debconf-Installer
- `debian-package/etc/`: mitgelieferte Standarddateien, sofern vorhanden

## Voraussetzungen und Hinweise

Es werden keine SMTP- oder POP3-Zugangsdaten im Repository veröffentlicht. Produktive Konfigurationen werden beim Installieren erzeugt und gehören nicht ins Git.

## Lizenz

MIT-Lizenz, Copyright (c) 2026 arminmoradi96. Siehe [LICENSE](LICENSE). Externe Abhängigkeiten behalten ihre eigenen Lizenzbedingungen.

Projektidee / Project idea: arminmoradi96. Entwicklung mit Unterstützung von OpenAI ChatGPT und Anthropic Claude / Development assisted by OpenAI ChatGPT and Anthropic Claude.

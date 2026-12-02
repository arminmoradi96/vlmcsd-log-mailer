# Änderungen / Changelog

## 1.0.5

- Fehler behoben: Ein Update hat die vorhandene Konfiguration mit veralteten, in debconf gespeicherten Werten überschrieben (z. B. falscher SMTP-Benutzer oder falsches Passwort). Jetzt werden vor jedem Update und bei `dpkg-reconfigure` die Werte aus der installierten Konfigurationsdatei übernommen. Die Datei auf dem Server gilt damit immer; `dpkg-reconfigure` zeigt die aktuellen Werte als Vorschlag. Passwörter werden nicht in debconf gespeichert; ein leeres Passwortfeld behält das vorhandene.

## 1.0.4

- Fehler behoben: Mit einem anderen Dienstbenutzer als root konnte die Konfiguration nicht gelesen werden. Sie gehört jetzt `root:<Gruppe des Benutzers>` mit Modus 640.
- Einrichtungsskript vereinfacht: bestehende Werte werden mit Python übernommen, ungültige Ports abgelehnt.
- Zusätzliche systemd-Absicherung; Datenschutzhinweis im README.
- Build setzt Dateirechte selbst (Upload über die GitHub-Weboberfläche verliert Ausführungsrechte).

## 1.0.3

- Erste veröffentlichte Fassung.

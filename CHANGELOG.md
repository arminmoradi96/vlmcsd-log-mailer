# Änderungen / Changelog

## 1.0.4

- Fehler behoben: Mit einem anderen Dienstbenutzer als root konnte die Konfiguration nicht gelesen werden. Sie gehört jetzt `root:<Gruppe des Benutzers>` mit Modus 640.
- Einrichtungsskript vereinfacht: bestehende Werte werden mit Python übernommen, ungültige Ports abgelehnt.
- Zusätzliche systemd-Absicherung; Datenschutzhinweis im README.
- Build setzt Dateirechte selbst (Upload über die GitHub-Weboberfläche verliert Ausführungsrechte).

## 1.0.3

- Erste veröffentlichte Fassung.

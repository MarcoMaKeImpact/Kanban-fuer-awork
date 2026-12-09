# Kanban für awork (inoffiziell)

**Ein projektübergreifendes Kanban-Board für [awork](https://www.awork.com) als einzelne HTML-Datei.**
Datei öffnen, API-Key eintragen, fertig. Kein Server, kein Hosting, kein Build, keine Abhängigkeiten.

[![Lizenz: MIT](https://img.shields.io/badge/Lizenz-MIT-blue.svg)](LICENSE)
![Status: Beta](https://img.shields.io/badge/Status-Beta-orange.svg)
![Kein Build](https://img.shields.io/badge/Build-keiner-brightgreen.svg)
[![Checks](https://github.com/MarcoMaKeImpact/Kanban-fuer-awork/actions/workflows/checks.yml/badge.svg)](https://github.com/MarcoMaKeImpact/Kanban-fuer-awork/actions/workflows/checks.yml)

> **Inoffizielles Community-Projekt, Beta** (im Alltag im Einsatz, bisher von einer Person getestet). Nicht von awork entwickelt, geprüft oder unterstützt.
> Nutzung auf eigene Verantwortung, ohne Gewähr und ohne Support-Zusage.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/board-dunkel.png">
  <img alt="Kanban-Board mit den Spalten To do, In Bearbeitung, Blockiert und Fertig (Demo-Daten)" src="docs/board-hell.png">
</picture>

<sub>Screenshots mit erfundenen Demo-Daten.</sub>

---

## Inhalt

- [Warum?](#warum)
- [Funktionen](#funktionen)
- [Schnellstart](#schnellstart)
- [API-Client anlegen (ausführlich)](docs/api-client-einrichten.md)
- [Sicherheit – bitte lesen](#sicherheit--bitte-lesen)
- [Häufige Probleme](#häufige-probleme)
- [Der optionale Proxy](#der-optionale-proxy)
- [Wie es funktioniert](#wie-es-funktioniert)
- [Grenzen](#grenzen)
- [Mitmachen](#mitmachen)
- [Lizenz und Marke](#lizenz-und-marke)

## Warum?

awork zeigt Aufgaben als Board je Projekt. Wer in mehreren Projekten gleichzeitig arbeitet, möchte aber oft **alles auf einen Blick** sehen: Was liegt heute an, was hängt, was ist überfällig, egal in welchem Projekt. Genau dafür ist dieses Board gedacht.

## Funktionen

- **Alle Projekte auf einem Board** in vier Spalten: *To do, In Bearbeitung, Blockiert, Fertig*
- **Drag & Drop** ändert den Status direkt in awork. Auch bei langen Listen: Die Zielspalte richtet sich nur nach der Richtung, am Mauszeiger steht das Ziel (z. B. „→ Fertig“)
- **Filter** nach Person und Projekt, dazu eine Textsuche (Name oder Aufgaben-Nummer)
- **Farben nach Fälligkeit**
  | Farbe | Bedeutung |
  |---|---|
  | 🔴 Rot | überfällig |
  | 🟠 Orange | heute fällig |
  | 🟡 Gelb | in den nächsten 5 Tagen fällig |
  | 🟢 Gedämpftes Grün | erledigt |
- **Stern ★ bei Aufgaben mit Priorität**
- **Beschriftungen unten rechts auf jeder Karte**, die Suche findet auch Beschriftungen
- **Details und Bearbeiten in einem Schritt:** Klick klappt die Karte auf, „Details bearbeiten“ öffnet ein Fenster, in dem sich Name, Fälligkeit (Datumswähler), Priorität, Beschriftungen und Zuweisung direkt ändern lassen. Darunter stehen Beschreibung, Checkliste, Zeiten und Kommentaranzahl, „In awork öffnen“ springt zur Aufgabe
- **Hell, Dunkel oder Auto** (folgt dem System)
- **Aktualisiert sich alle 3 Minuten** von selbst (nur wenn der Tab sichtbar ist)

**Aufgabe direkt im Board bearbeiten:**

<img alt="Detail-Fenster mit Feldern für Name, Fälligkeit, Priorität, Beschriftungen und Zuweisung (Demo-Daten)" src="docs/bearbeiten.png" width="560">

## Schnellstart

**Voraussetzungen**

- Ein awork-Konto mit Adminrechten oder Zugriff auf die Workspace-Einstellungen (nötig, um einen API-Client anzulegen)
- Ein aktueller Browser (Chrome, Edge, Firefox, Safari)
- Jedes Projekt braucht Status der Typen *To do, In Bearbeitung, Blockiert* und *Fertig*. Fehlt „Blockiert“ in einem Projekt, lassen sich dessen Karten nicht in diese Spalte ziehen. Lege ihn dann in den Projekteinstellungen unter *Aufgabenstatus* an (Typ „Blockiert“).

**Einrichtung**

1. Dieses Repository herunterladen: grüner Button **Code → Download ZIP** oder
   ```bash
   git clone https://github.com/MarcoMaKeImpact/Kanban-fuer-awork.git
   ```
2. In awork einen **API-Client** anlegen und dort einen **API-Key** erzeugen:
   **Einstellungen → Integrationen → API Clients → + API Client**, danach beim Client **⋮ → API-Keys verwalten → +**.
   Empfohlene Rechte: *Arbeit* = Lesen und bearbeiten, *Nutzer* = Lesen.
   👉 **Schritt für Schritt mit allen Details: [docs/api-client-einrichten.md](docs/api-client-einrichten.md)**
3. Den Key kopieren (Schlüsselsymbol). Verwendet wird der API-Key, **nicht** das Client Secret.
4. `src/index.html` per Doppelklick im Browser öffnen.
5. Den Key einfügen. Die Workspace-Adresse (z. B. `https://deinname.awork.com`) ist optional: Sie wird meist automatisch erkannt und dient nur dem Button „In awork öffnen“.
6. **Speichern und laden** klicken.

## Sicherheit – bitte lesen

- Ein awork-API-Key ist **dauerhaft gültig**, **an keine Person gebunden** und hat **weitreichende Rechte** im Workspace. Behandle ihn wie ein Passwort.
- Der Key wird im `localStorage` deines Browsers gespeichert und **ausschließlich an die awork-API** gesendet. Das Tool lädt keine externen Skripte, nutzt kein Tracking und sendet keine Daten an Dritte.
- Nutze das Tool nur auf Rechnern, denen du vertraust. Auf geteilten Rechnern den Key nach der Nutzung über „Token“ entfernen und in awork löschen.
- Gib den Key nie weiter und poste ihn nirgends, auch nicht in Issues, Support-Anfragen oder Screenshots.
- Besteht der Verdacht, dass er bekannt geworden ist: in awork sofort löschen und neu erzeugen.
- Hast du die Datei von jemand anderem erhalten, lies den Quelltext, bevor du deinen Key einträgst. Er ist unverschlüsselt, ohne Abhängigkeiten und rund 20 KB groß. Die Originalversion liegt in diesem Repository.

Sicherheitslücken bitte nicht öffentlich melden, siehe [SECURITY.md](SECURITY.md).

## Häufige Probleme

| Meldung | Ursache und Lösung |
|---|---|
| `Netzwerk/CORS: Anfrage blockiert` | Der Browser lässt die direkte Anfrage nicht zu. Starte `python3 tools/proxy.py` und trage unter „Token“ als API-Adresse `http://localhost:8787/api/v1` ein. |
| `401 … Bad token; invalid JSON` | Der eingefügte Wert ist kein gültiger Key, meist wurde das Client Secret eingefügt. Den Key unter „API-Keys verwalten“ erzeugen und über das Schlüsselsymbol kopieren. |
| `401`/`403` bei `/tasks` oder `/users` | Dem Key fehlen Rechte. Prüfe die Bereiche *Arbeit* und *Nutzer* ([Anleitung](docs/api-client-einrichten.md#welche-zugriffsrechte-wählen)). Das Tool versucht bei `/tasks` außerdem, projektweise nachzuladen. |
| Karte springt zurück, Meldung „Verschieben fehlgeschlagen“ | Meist darf der Key nur lesen: Bereich *Arbeit* braucht „Lesen und bearbeiten“. |
| Karte springt zurück, Meldung „hat keinen Status …“ | Im Projekt fehlt der Zielstatus (siehe Voraussetzungen). |

## Der optionale Proxy

`tools/proxy.py` ist ein winziger Proxy, der nur die Python-Standardbibliothek nutzt. Er lauscht ausschließlich auf `127.0.0.1:8787`, reicht Anfragen unverändert an `https://api.awork.com` weiter und ergänzt CORS-Header. Er läuft nur auf deinem Rechner und speichert nichts.

```bash
python3 tools/proxy.py
```

## Wie es funktioniert

```
Browser (src/index.html)  ──Bearer-Key──▶  api.awork.com/api/v1
        │                                      ▲
        └── optional: tools/proxy.py (localhost:8787) ──┘
```

- Geladen werden alle offenen Aufgaben und die in den letzten 7 Tagen erledigten (`GET /tasks`, Fallback projektweise über `/projects/{id}/projecttasks`).
- Die Status-IDs sind in awork projektspezifisch. Das Board liest sie je Projekt (`/projects/{id}/taskstatuses`) und ordnet sie über den Statustyp den Spalten zu.
- Beim Verschieben ruft es `POST /tasks/changestatuses` auf. Schlägt das fehl, springt die Karte zurück.
- Einstellungen liegen im `localStorage`: `aw_token`, `aw_base`, `aw_user`, `aw_ws`, `aw_theme`.

## Grenzen

- Beta: im täglichen Live-Einsatz, bisher aber nur von einer Person und in einem Workspace getestet
- Es werden nur offene und in den letzten 7 Tagen erledigte Aufgaben geladen
- Keine neuen Aufgaben, Kommentare, Beschreibungen oder Zeiterfassung: dafür bleibt awork das Werkzeug
- Der Status „Review“ erscheint in der Spalte „In Bearbeitung“
- awork kann seine API ändern und das Tool damit brechen

Ideen für die Weiterentwicklung stehen in der [CHANGELOG.md](CHANGELOG.md) unter „Geplant“.

## Mitmachen

Fehlerberichte, Ideen und Pull Requests sind willkommen. Bitte vorher kurz [CONTRIBUTING.md](CONTRIBUTING.md) lesen. Das Projekt wird in der Freizeit gepflegt, Antworten können also dauern.

## Lizenz und Marke

[MIT](LICENSE), Verwendung ohne Gewähr.

awork ist eine Marke der awork GmbH. Dieses Projekt steht in keiner Verbindung zur awork GmbH und wird von ihr weder unterstützt noch geprüft. Der Name „awork“ wird nur beschreibend verwendet.

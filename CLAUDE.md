# Projekt: Kanban für awork (inoffiziell)

Ein-Datei-Tool (`src/index.html`, Vanilla JS, kein Build), das awork-Aufgaben projektübergreifend als Kanban-Board zeigt. Läuft lokal im Browser, spricht direkt mit der awork-API (Bearer-Token). Optionaler Proxy: `tools/proxy.py` (CORS).

## Stand
- Beta. Im Live-Einsatz mit echten awork-Daten, aber nur von einer Person in einem Workspace getestet.
- Spalten: To do / In Bearbeitung / Blockiert / Fertig (awork-Statustypen todo, progress, stuck, done; review wird als progress angezeigt).
- Features: Drag & Drop (POST /tasks/changestatuses), Filter Person/Projekt, Suche, Farben (heute orange, 5 Tage gelb, überfällig rot, erledigt gedämpft grün), Karte aufklappen, Detail-Popup, Dark Mode (auto/hell/dunkel), Auto-Refresh 3 min.
- Einstellungen im localStorage: aw_token, aw_base, aw_user, aw_ws, aw_theme.

## awork-API-Notizen
- Basis: https://api.awork.com/api/v1, Header `Authorization: Bearer <key>`.
- Key: Einstellungen → Integrationen → API-Clients → ⋮ → API-Keys verwalten. Client Secret ist KEIN Token ("Bad token; invalid JSON").
- Filter (OData-artig): `assignees/any(a: a/id eq guid'…')`, `taskStatus/type ne 'done'`, `closedOn gt datetime'YYYY-MM-DDT00:00:00'`.
- Status-IDs sind pro Projekt: GET /projects/{id}/taskstatuses (Typen todo, progress, review, stuck, done). Neuer Status: POST /projects/{id}/taskstatuses {name,type,order}.
- Statuswechsel: POST /tasks/changestatuses, Body `[{taskId,statusId,order:null}]`.
- Zuweisung: POST /tasks/{id}/setassignees (ersetzt alle).
- Fallback, falls /tasks 401 liefert: /projects + /projects/{id}/projecttasks.
- Gespeicherte Ansichten (POST /me/filters/tasks/fromquery) speichern nur Filter, kein Layout/Sortierung/Spalten.

## Offene Punkte
- Mit weiteren Workspaces und Personen testen (Feldnamen für Checkliste, assignees, commentCount, trackedDuration; CORS in verschiedenen Browsern).
- Empfohlene Key-Bereiche (Arbeit = Lesen und bearbeiten, Nutzer = Lesen) mit einem bereichsbeschränkten Key verifizieren.
- Fehlender Status "Blockiert" in einem Projekt: Tool sollte das erkennen und anbieten, ihn anzulegen.
- Tests mit simulierter API, kleine Struktur (JS/CSS aus der HTML-Datei lösen).
- Lizenzinhaber in LICENSE ggf. ersetzen, Release als "Beta, inoffiziell, kein Support" kennzeichnen.

## Prüfen
- `./scripts/check.sh` (JS-Syntax, Python-Proxy, Footer-Hinweis); läuft auch in GitHub Actions (`.github/workflows/checks.yml`).
- Screenshots in `docs/` nur mit erfundenen Demo-Daten.

## Regeln
- Keine echten Tokens, Workspace-URLs oder Personennamen im Repo.
- Kommunikation und README auf Deutsch, Code-Kommentare knapp.
- Community-Beitrag (awork Community, Kategorie "Hilfe, Tipps und Use-Cases"): ohne Werbung, "inoffiziell", kein Eindruck einer Verbindung zu awork.
- Marke: "awork" nur beschreibend verwenden ("für awork"), nie als Produktname des Tools, kein awork-Logo, keine awork-Grafiken, keine Farben/Typografie von awork. Footer-Hinweis in `src/index.html` (inoffiziell, keine Haftung) nicht entfernen.

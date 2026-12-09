# Projekt: Kanban für awork (inoffiziell)

Ein-Datei-Tool (`src/index.html`, Vanilla JS, kein Build), das awork-Aufgaben projektübergreifend als Kanban-Board zeigt. Läuft lokal im Browser, spricht direkt mit der awork-API (Bearer-Token). Optionaler Proxy: `tools/proxy.py` (CORS).

## Stand
- Beta. Im Live-Einsatz mit echten awork-Daten, aber nur von einer Person in einem Workspace getestet.
- Spalten: To do / In Bearbeitung / Blockiert / Fertig (awork-Statustypen todo, progress, stuck, done; review wird als progress angezeigt).
- Features: Drag & Drop (POST /tasks/changestatuses), Filter Person/Projekt, Suche, Farben (heute orange, 5 Tage gelb, überfällig rot, erledigt gedämpft grün), Karte aufklappen, Detail-Popup mit Bearbeiten (Name, dueOn, isPrio, Tags, Zuweisung), Tags auf Karten, Dark Mode (auto/hell/dunkel), Auto-Refresh 3 min.
- Einstellungen im localStorage: aw_token, aw_base, aw_user, aw_ws, aw_theme.

## awork-API-Notizen
- Basis: https://api.awork.com/api/v1, Header `Authorization: Bearer <key>`.
- Key: Einstellungen → Integrationen → API-Clients → ⋮ → API-Keys verwalten. Client Secret ist KEIN Token ("Bad token; invalid JSON").
- Filter (OData-artig): `assignees/any(a: a/id eq guid'…')`, `taskStatus/type ne 'done'`, `closedOn gt datetime'YYYY-MM-DDT00:00:00'`.
- Status-IDs sind pro Projekt: GET /projects/{id}/taskstatuses (Typen todo, progress, review, stuck, done). Neuer Status: POST /projects/{id}/taskstatuses {name,type,order}.
- Statuswechsel: POST /tasks/changestatuses, Body `[{taskId,statusId,order:null}]`.
- Bearbeiten: PUT /tasks/{id} setzt fehlende Felder auf null, daher vorher GET und description, laneOrder, plannedDuration, startOn unverändert mitschicken. Tags: POST /tasks/{id}/addtags bzw. /deletetags `[{name}]`. Zuweisung: POST /tasks/{id}/setassignees `[userId]` (ersetzt alle). Neues dueOn als Tagesende lokaler Zeit.
- Fallback, falls /tasks 401 liefert: /projects + /projects/{id}/projecttasks.

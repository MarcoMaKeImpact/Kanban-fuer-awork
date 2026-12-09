# Mitmachen

Danke, dass du helfen möchtest! Ein paar Hinweise, damit es für alle einfach bleibt.

## Grundsätze

- **Eine Datei, kein Build.** `src/index.html` soll per Doppelklick laufen: Vanilla JS, kein Framework, keine externen Skripte, Schriften oder CDNs.
- **Keine Daten an Dritte.** Das Tool spricht ausschließlich mit der awork-API (bzw. dem lokalen Proxy).
- **Keine echten Daten im Repo.** Keine API-Keys, Workspace-Adressen oder Namen echter Personen, auch nicht in Screenshots, Issues oder Tests.
- **Inoffiziell bleiben.** „awork“ nur beschreibend verwenden („für awork“), kein awork-Logo, keine awork-Grafiken, Farben oder Typografie. Den Footer-Hinweis in `src/index.html` nicht entfernen.
- **Sprache:** Oberfläche und Dokumentation auf Deutsch, Code-Kommentare knapp.

## Fehler melden

Bitte ein [Issue](../../issues/new/choose) anlegen und angeben:

- Browser und Version
- die angezeigte Meldung (ohne Key!)
- was du erwartet hast und was passiert ist

## Pull Requests

1. Forken und einen Branch anlegen.
2. Änderung klein und fokussiert halten.
3. Lokal prüfen:
   ```bash
   ./scripts/check.sh
   ```
4. Im Browser testen, idealerweise gegen einen Test-Workspace.
5. Eintrag in `CHANGELOG.md` unter „Unveröffentlicht“ ergänzen.

## Nützliches zur awork-API

- Basis: `https://api.awork.com/api/v1`, Header `Authorization: Bearer <key>`
- Status-IDs sind pro Projekt: `GET /projects/{id}/taskstatuses` (Typen `todo`, `progress`, `review`, `stuck`, `done`)
- Statuswechsel: `POST /tasks/changestatuses` mit `[{taskId, statusId, order: null}]`
- Filter (OData-artig), z. B. `assignees/any(a: a/id eq guid'…')`, `taskStatus/type ne 'done'`
- Fallback, falls `/tasks` mit 401 antwortet: `/projects` + `/projects/{id}/projecttasks`

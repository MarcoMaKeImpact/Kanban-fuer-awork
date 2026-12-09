# API-Client und API-Key in awork anlegen

Das Board braucht einen **API-Key**, um deine Aufgaben aus awork zu lesen und Status zu ändern. Den Key erzeugst du über einen **API-Client** (in awork auch „Client Application“ genannt). Das dauert etwa zwei Minuten.

> **Du brauchst Adminrechte** oder Zugriff auf die Workspace-Einstellungen. Ohne diese Rechte fehlt der Menüpunkt. Bitte dann eine Admin-Person, die Schritte für dich zu erledigen.

## Schritt 1: API-Client anlegen

1. Öffne in awork die **Einstellungen** (Zahnradsymbol links unten im Hauptmenü).
2. Gehe zu **Integrationen** und scrolle zum Bereich **API Clients**.
3. Klicke auf **+ API Client**.
4. Fülle das Formular aus:
   | Feld | Was eintragen? |
   |---|---|
   | **Name** | frei wählbar, z. B. `Kanban-Board` |
   | **Client ID** | frei wählbar, muss im Workspace eindeutig sein, z. B. `kanban-board` |
   | **Redirect URL** | wird für einen API-Key nicht gebraucht. Falls das Formular trotzdem eine verlangt, trage z. B. `http://localhost` ein. |
5. Klicke auf **Speichern**.

Nach dem Speichern zeigt awork ein **Client Secret** an. **Das brauchst du für das Board nicht.** Das Secret ist kein API-Key. Trägst du es ein, meldet das Board `401 … Bad token`.

## Schritt 2: API-Key erzeugen

1. Wähle deinen neuen Client in der Liste der API Clients aus.
2. Klicke auf das **Drei-Punkte-Symbol (⋮)** und wähle **API-Keys verwalten**.
3. Klicke auf **+**, um einen neuen Key anzulegen, und gib ihm einen Namen, z. B. `Kanban auf meinem Laptop`.
4. Wähle die **Zugriffsrechte** (siehe unten), falls awork sie abfragt.
5. Speichere den Key.
6. Klicke rechts auf das **kleine Schlüsselsymbol**, um den Key zu **kopieren**.

## Schritt 3: Key im Board eintragen

1. Öffne `src/index.html` im Browser.
2. Füge den kopierten Key in das Feld **API-Token** ein.
3. Optional: Trage deine Workspace-Adresse ein (z. B. `https://deinname.awork.com`). Meist wird sie automatisch erkannt.
4. Klicke auf **Speichern und laden**.

## Welche Zugriffsrechte wählen?

Neue Keys starten in awork mit **Kein Zugriff** für alle Bereiche. Gib nur frei, was das Board braucht:

| Bereich | Empfehlung | Wofür das Board ihn nutzt |
|---|---|---|
| **Arbeit** | **Lesen und bearbeiten** | Aufgaben, Projekte, Aufgabenstatus und Checklisten lesen, Status per Drag & Drop ändern |
| **Nutzer** | **Lesen** | Personenliste für den Filter „Aufgaben von“ |
| **Workspace-Einstellungen** | Kein Zugriff | wird nicht gebraucht |
| **awork AI** | Kein Zugriff | wird nicht gebraucht |

Gut zu wissen:

- Reicht dir eine **reine Ansicht**, setze **Arbeit** auf **Lesen**. Das Board zeigt dann alles an, Verschieben per Drag & Drop schlägt aber fehl, und die Karte springt zurück.
- „Lesen und bearbeiten“ erlaubt laut awork grundsätzlich auch **Löschen**. Das Board selbst löscht nichts, es ändert nur den Status von Aufgaben. Der Key könnte es aber, deshalb gut aufbewahren.
- Das Board ist im Live-Einsatz, die Bereichs-Empfehlung oben wurde aber aus den genutzten API-Aufrufen abgeleitet und noch nicht mit einem bereichsbeschränkten Key durchgetestet. Meldet das Board `401` oder `403`, prüfe zuerst die Bereiche. **Vollzugriff** nur als letzten Ausweg wählen: Ein solcher Key hat Admin-Rechte im ganzen Workspace.
- Die Rechte eines bestehenden Keys lassen sich nicht nachträglich ändern. Lege dann einen neuen Key an, trage ihn im Board ein (Button **Token**) und lösche den alten.

## Key wieder entfernen

- **Im Board:** Klicke auf **Token**, leere das Feld und speichere. Der Key ist dann aus dem Browser entfernt.
- **In awork:** Unter **API-Keys verwalten** den Key löschen. Ab dann funktioniert er nirgends mehr. Das solltest du immer tun, wenn du das Board nicht mehr nutzt oder der Key bekannt geworden sein könnte.

## Weiterführend

- awork-Hilfe: [Client Applications und API Keys](https://support.awork.com/de/articles/client-applications-und-api-keys-7UhbRvR23vP7)
- awork-Entwicklerdoku: [Authentication](https://developers.awork.com/authentication)

Menünamen können sich in awork ändern. Stimmt etwas nicht mehr, freuen wir uns über ein Issue.

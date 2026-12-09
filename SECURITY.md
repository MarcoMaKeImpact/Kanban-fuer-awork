# Sicherheit

## Eine Lücke melden

Bitte melde Sicherheitsprobleme **nicht** als öffentliches Issue, sondern über
[GitHub → Security → Report a vulnerability](../../security/advisories/new) (private Meldung).

Beschreibe kurz, was passiert und wie es sich nachstellen lässt. **Schicke niemals einen echten API-Key mit.**

Es handelt sich um ein ehrenamtliches Projekt ohne Support-Zusage. Meldungen werden nach bestem Wissen geprüft.

## Wie das Tool mit deinem Key umgeht

- Der Key liegt im `localStorage` des Browsers und wird nur an die eingetragene API-Adresse gesendet (Standard: `https://api.awork.com/api/v1`).
- Es gibt keine externen Skripte, kein Tracking und keinen Server.
- Der optionale Proxy (`tools/proxy.py`) lauscht nur auf `127.0.0.1`, reicht Anfragen an awork weiter und speichert nichts.

## Wenn ein Key bekannt geworden ist

In awork unter **Einstellungen → Integrationen → API-Clients → ⋮ → API-Keys verwalten** den Key sofort löschen und einen neuen erzeugen.

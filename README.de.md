# ✈ Flight Deck – ein Aviation-Theme für Web Logbook

Ein modernes Theme in Dunkelblau für [Web Logbook](https://github.com/vsimakhin/web-logbook), das selbst gehostete Flugbuch für Piloten.
Es besteht aus CSS und ein paar Zeilen JavaScript, die App muss nicht neu gebaut werden. Funktioniert im hellen und dunklen Modus.

🇬🇧 [English version](README.md)

| Hell | Dunkel |
|---|---|
| ![Flugbuch hell](screenshots/logbook-light.png) | ![Flugbuch dunkel](screenshots/logbook-dark.png) |
| ![Dashboard hell](screenshots/dashboard-light.png) | ![Dashboard dunkel](screenshots/dashboard-dark.png) |

## Funktionen

- **Navy als Akzentfarbe**; Bernstein und Grün wie im Cockpit nur für Warnungen und Erfolg
- **Aviation-Details:** Top-Bar mit Runway-Kante und gestrichelter Flugroute, Kartenraster und Kompassrose im Hintergrund, Abschnittstitel mit Wegpunkten, Speed-Tape-Skalen in den Kennzahl-Kacheln, Start-/Landesymbole vor den Flugplätzen
- **Schriften:** [Manrope](https://github.com/sharanda/manrope) für die Oberfläche, [B612 Mono](https://github.com/polarsys/b612) – die für Airbus-Cockpitdisplays entwickelte Schrift – für ICAO-Codes und Kennzeichen
- **Keine externen Anfragen:** Die Schriften sind in `custom.css` eingebettet. Es wird nichts von Google oder anderen CDNs geladen – datenschutzfreundlich und offline nutzbar.
- Gut lesbare Currency-Statusbalken; die Warnfarben der App bleiben erhalten
- Berücksichtigt `prefers-reduced-motion`

## Voraussetzungen

Web Logbook **ab Version 5.0.0** (die Option `-custom-dir` gibt es seit 5.0.0-alpha2).
Getestet mit Web Logbook 5.0.0.

## Installation

1. `theme/custom.css` und `theme/custom.js` herunterladen (oder das ZIP aus dem [aktuellen Release](../../releases/latest)).
2. Beide Dateien in einen gemeinsamen Ordner legen, z. B. `/data/custom`.
3. Web Logbook mit diesem Ordner starten:

   ```bash
   ./web-logbook -custom-dir /data/custom
   ```

4. Seite mit **Strg+F5** neu laden. Spätere Änderungen an CSS/JS brauchen nur einen Reload, keinen Neustart.

### Docker Compose

Den Theme-Ordner in ein eingebundenes Volume legen und das Flag bei `command` ergänzen:

```yaml
services:
  web-logbook:
    image: vsimakhin/web-logbook:latest
    ports:
      - "4000:4000"
    command: >
      -custom-dir /data/custom
    volumes:
      - ./data:/data        # Theme-Dateien liegen auf dem Host in ./data/custom/
```

```bash
mkdir -p data/custom
cp custom.css custom.js data/custom/
docker compose up -d      # erstellt den Container neu – ein einfaches `docker restart` behält den alten Befehl
```

Wer MySQL/MariaDB nutzt, behält seine `-engine`- und `-dsn`-Flags und hängt nur `-custom-dir /data/custom` an.

## Anpassen

Alle Farben sind CSS-Variablen oben in `custom.css` (`--fd-…`). Der erste Block gilt für den hellen Modus, der Block darunter (`body:has(button[aria-label="Switch to light mode"])`) für den dunklen.

| Variable | Zweck |
|---|---|
| `--fd-navy`, `--fd-navy-deep` | Hauptakzent (Buttons, aktiver Menüpunkt, Kanten) |
| `--fd-navy-text` | Akzentfarbe für Text und Icons |
| `--fd-rose-opacity` | Sichtbarkeit der Kompassrose |
| `--fd-grid`, `--fd-grid-major` | Linien des Kartenrasters |
| `--fd-r`, `--fd-r-sm` | Eckenradius |
| `--fd-airport-icon` | `inline-block` zeigt, `none` blendet die Start-/Landesymbole aus |

Für größere Änderungen `src/flight-deck.css` bearbeiten und `theme/custom.css` neu erzeugen (bettet die Schriften ein):

```bash
python3 tools/build.py
```

## Bekannte Einschränkungen

- Das Theme setzt auf die Material-UI-Klassennamen der App. Eine künftige Web-Logbook-Version kann das Markup ändern und ein Update des Themes nötig machen.
- Hell/Dunkel wird über die Beschriftung des Umschalt-Buttons der App erkannt („Switch to light mode“).

## Danksagung

- Idee und `-custom-dir`-Ansatz inspiriert von [web-logbook-horizon](https://github.com/benbox69/web-logbook-horizon) von benbox69 (MIT).
- Verwendete Fremd-Assets stehen in [NOTICE.md](NOTICE.md).
- Dieses Theme wurde mit KI-Unterstützung ([Claude](https://claude.ai) von Anthropic) erstellt und vom Autor geprüft und getestet.

Keine Verbindung zu Web Logbook, Airbus oder dem B612-Projekt.

## Lizenz

[MIT](LICENSE) für den Theme-Code. Schriften: SIL Open Font License 1.1. Icons: Apache License 2.0. Siehe [NOTICE.md](NOTICE.md).

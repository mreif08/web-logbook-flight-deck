# ✈ Flight Deck — an aviation theme for Web Logbook

A modern, navy-blue skin for [Web Logbook](https://github.com/vsimakhin/web-logbook), the self-hosted pilot logbook.
CSS + a few lines of JavaScript, no rebuild of the app needed. Works in light and dark mode.

🇩🇪 [Deutsche Anleitung](README.de.md)

| Light | Dark |
|---|---|
| ![Logbook light](screenshots/logbook-light.png) | ![Logbook dark](screenshots/logbook-dark.png) |
| ![Dashboard light](screenshots/dashboard-light.png) | ![Dashboard dark](screenshots/dashboard-dark.png) |

## Features

- **Navy blue accent** with cockpit-style signal colors (amber/green) reserved for warnings and success
- **Aviation details:** runway-edge top bar with a dashed flight route, aeronautical chart grid and compass rose in the background, waypoint section titles, speed-tape scales on the stat tiles, takeoff/landing symbols in front of airports
- **Typography:** [Manrope](https://github.com/sharanda/manrope) for the interface, [B612 Mono](https://github.com/polarsys/b612) — the typeface designed for Airbus cockpit displays — for ICAO codes and registrations
- **No external requests:** fonts are embedded in `custom.css`, so nothing is loaded from Google or other CDNs. Privacy-friendly and works offline.
- Readable currency status bars, warning colors of the app are kept
- Respects `prefers-reduced-motion`

## Requirements

Web Logbook **5.0.0 or newer** (the `-custom-dir` option was introduced in 5.0.0-alpha2).
Tested with Web Logbook 5.0.0.

## Installation

1. Download `theme/custom.css` and `theme/custom.js` (or the ZIP from the [latest release](../../releases/latest)).
2. Put both files into one folder, e.g. `/data/custom`.
3. Start Web Logbook with the custom directory:

   ```bash
   ./web-logbook -custom-dir /data/custom
   ```

4. Reload the page with **Ctrl+F5**. Later edits of the CSS/JS only need a reload, no restart.

### Docker Compose

Keep the theme folder inside a mounted volume and add the flag to `command`:

```yaml
services:
  web-logbook:
    image: vsimakhin/web-logbook:latest
    ports:
      - "4000:4000"
    command: >
      -custom-dir /data/custom
    volumes:
      - ./data:/data        # theme files go to ./data/custom/ on the host
```

```bash
mkdir -p data/custom
cp custom.css custom.js data/custom/
docker compose up -d      # recreates the container — a plain `docker restart` keeps the old command
```

If you use MySQL/MariaDB, keep your existing `-engine` and `-dsn` flags and just append `-custom-dir /data/custom`.

## Customizing

All colors are CSS variables at the top of `custom.css` (`--fd-…`). The first block is the light mode, the block below (`body:has(button[aria-label="Switch to light mode"])`) the dark mode.

| Variable | Purpose |
|---|---|
| `--fd-navy`, `--fd-navy-deep` | Main accent (buttons, active menu item, edges) |
| `--fd-navy-text` | Accent used for text and icons |
| `--fd-rose-opacity` | Visibility of the compass rose |
| `--fd-grid`, `--fd-grid-major` | Chart grid lines |
| `--fd-r`, `--fd-r-sm` | Corner radius |
| `--fd-airport-icon` | `inline-block` shows, `none` hides the takeoff/landing icons |

For larger changes edit `src/flight-deck.css` and rebuild `theme/custom.css` (embeds the fonts):

```bash
python3 tools/build.py
```

## Repository layout

```
theme/      ready-to-use custom.css (fonts embedded) and custom.js
src/        theme source without fonts
fonts/      WOFF2 font files + their licenses
tools/      build script
screenshots/
```

## Known limitations

- The theme styles the app's Material UI class names. A future Web Logbook release may change markup and require an update of the theme.
- Light/dark detection uses the label of the app's theme switch button ("Switch to light mode").

## Credits

- Idea and `-custom-dir` approach inspired by [web-logbook-horizon](https://github.com/benbox69/web-logbook-horizon) by benbox69 (MIT).
- Third-party assets are listed in [NOTICE.md](NOTICE.md).
- This theme was created with AI assistance ([Claude](https://claude.ai) by Anthropic) and reviewed and tested by the author.

Not affiliated with Web Logbook, Airbus or the B612 project.

## License

[MIT](LICENSE) for the theme code. Fonts: SIL Open Font License 1.1. Icons: Apache License 2.0. See [NOTICE.md](NOTICE.md).

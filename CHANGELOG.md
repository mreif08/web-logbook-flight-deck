# Changelog

## 1.0.2 — 2026-11-30

- Fix: on small screens (mobile view, below 900 px) the flight route in the top bar overlapped the title and buttons. It is now hidden there; the runway edge stays.

## 1.0.1 — 2026-11-30

- Fix: airport codes in the logbook were cut off. The departure/arrival cells are more compact now (smaller takeoff/landing icon, 12 px font, no extra letter spacing, less padding).
- New variable `--fd-airport-icon`: set it to `none` to hide the takeoff/landing icons.

## 1.0.0 — 2026-11-30

First release.

- Navy blue light and dark theme for Web Logbook 5.0.0+ (`-custom-dir`)
- Aviation details: runway top bar with flight route, chart grid and compass rose, waypoint section titles, speed-tape stat tiles, takeoff/landing symbols
- Embedded fonts Manrope and B612 Mono (no external requests)
- Readable currency status bars, app warning colors preserved
- Active sidebar item marker via `custom.js`

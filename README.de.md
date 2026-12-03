[🇬🇧 English](README.md) · [🇮🇹 Italiano](README.it.md) · [🇪🇸 Español](README.es.md) · [🇫🇷 Français](README.fr.md) · 🇩🇪 **Deutsch**

# CHEAPFLY

Findet echte Billigflüge — auch die mit Zwischenstopp, die weniger kosten —
und zeigt dir alle ehrlichen Tricks: Nachbarflughäfen, flexible Daten,
getrennte Tickets, Preisalarme.

![CHEAPFLY-Demo: billige Ziele und Tricks](docs/demo-cheapfly-de.gif)

![CHEAPFLY-Ergebnisbildschirm](docs/screenshot-cheapfly-de.png)

## Funktionsweise

1. `cheapfly anywhere --frm MIL --date-from 2026-05-01 --date-to 2026-05-31` —
   echte billigste Ziele (Ryanair, ohne Schlüssel).
2. `cheapfly tricks --frm MIL --to BCN --date 2026-05-01 --flex 3` —
   Stopp gegen direkt, billige Tage, Nachbarflughäfen (Amadeus gratis-Schlüssel).
3. `cheapfly watch add --frm MIL --to BCN --date … --target 60` — Alarme.
4. Ehrliche Regeln: `docs/WHERE_DATA.md`. Alle Tricks: `docs/TRICKS.md`.

## Die Versionen

- **PC** (`pc/`) : echte Python-Engine + CLI, in CI getestet (nie Netz in Tests).
- **Android** (`android/`) : echter Ryanair-Aufruf, gleicher Endpoint wie PC.
- **iOS** (`ios/`) : echter Ryanair-Aufruf, gleicher Endpoint wie PC.

## Schnellstart am PC

    python -m venv .venv
    source .venv/bin/activate
    pip install -e "pc[dev]"
    cheapfly anywhere --frm MIL --date-from 2026-05-01 --date-to 2026-05-31
    # Amadeus (gratis): AMADEUS_KEY/AMADEUS_SECRET für Klassiker

## Ehrliche Grenzen

Preise ändern sich stündlich und keine Gratis-API deckt alle Airlines ab:
CHEAPFLY fotografiert den Moment und sagt dir wann. Kein Hidden-City
(verboten), kein Scraping, keine erfundenen Zahlen.

## Monterey auf Mac Pro 2013 (Trashcan): TIPPS und WORKAROUNDS

Gedacht für diesen Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — 6-Kern-Xeon, 64 GB RAM, doppelte AMD FirePro D500 — mit macOS Monterey (12.x)**, dem letzten offiziellen macOS für dieses Gerät. Catalina wird weiterhin unterstützt: unten zusätzliche Hinweise für Monterey.

- **PC auf Monterey**: `python -m venv .venv && source .venv/bin/activate && pip install -e "pc[dev]"` mit Intel-Python von python.org; Tests laufen ohne Netz.
- **Android**: Mit Android Studio bauen (Version mit Monterey-Support — Java/JBR inklusive, kein JDK nötig).
- **WORKAROUND iOS**: `ios/` braucht Xcode (max. 14.2 auf Monterey): Für persönlichen Sideload OK, neueste APIs fehlen — sonst die `pc/`-Version nutzen.

## Lizenz

MIT — siehe `LICENSE`.

<p align="center">BoduareLabs ©</p>

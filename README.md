🇬🇧 **English** · [🇮🇹 Italiano](README.it.md) · [🇪🇸 Español](README.es.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md)

# CHEAPFLY

Finds real low-budget flights — including the ones with layovers that cost
less — and teaches you every honest trick to pay less: nearby airports,
flexible dates, split tickets, price watches.

![CHEAPFLY demo: cheap destinations and tricks](docs/demo-cheapfly-en.gif)

![CHEAPFLY results screen](docs/screenshot-cheapfly-en.png)

## How it works

1. `cheapfly anywhere --frm MIL --date-from 2026-05-01 --date-to 2026-05-31` —
   cheapest real destinations (Ryanair, no keys needed).
2. `cheapfly tricks --frm MIL --to BCN --date 2026-05-01 --flex 3` —
   layover vs direct, cheaper days, nearby airports (Amadeus free keys).
3. `cheapfly watch add --frm MIL --to BCN --date … --target 60` — price alerts.
4. Honest rules: `docs/WHERE_DATA.md`. All tricks: `docs/TRICKS.md`.

## The builds

- **PC** (`pc/`): real Python engine + CLI, tested in CI (no network in tests).
- **Android** (`android/`): real Ryanair call, same endpoint as the PC.
- **iOS** (`ios/`): real Ryanair call, same endpoint as the PC.

## PC quickstart

    python -m venv .venv
    source .venv/bin/activate
    pip install -e "pc[dev]"
    cheapfly anywhere --frm MIL --date-from 2026-05-01 --date-to 2026-05-31
    # Amadeus (free): AMADEUS_KEY/AMADEUS_SECRET for legacy carriers

## Honest limits

Prices change by the hour and no free API covers every airline: CHEAPFLY
photographs the moment and tells you when. No hidden-city (banned by
airlines), no scraping, no invented numbers.

## Monterey on Mac Pro 2013 (Trashcan): TIPS and WORKAROUNDS

Written for this Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — 6-core Xeon, 64 GB RAM, dual AMD FirePro D500 — running macOS Monterey (12.x)**, the last official macOS for this machine. Catalina is still supported: below are extra notes for Monterey.

- **PC on Monterey**: `python -m venv .venv && source .venv/bin/activate && pip install -e "pc[dev]"` with python.org Intel Python; tests run with no network.
- **Android**: build with Android Studio (a version that still supports Monterey — it bundles Java/JBR, no JDK to install).
- **WORKAROUND iOS**: `ios/` needs Xcode (max 14.2 on Monterey): fine for personal sideload, newest APIs missing — otherwise use the `pc/` version.

## License

MIT — see `LICENSE`.

<p align="center">BoduareLabs ©</p>

## Linea base di pensiero — metodo "Ruoli, non contenitori" (2026-12-26)
Vedi `METODO-LINEA-BASE.md` nella root di questa repo (testo completo, 8 fasi).
Attivala con: "applica la linea base" / "brainstorming vero" / "non e' il massimo".
Regola: classifica prima i vincoli (H hard / E engineering / C convenzionale / I ignoto), separa i ruoli dai contenitori, prototipo minimo con soglia scritta prima. Ogni "impossibile" va datato: "impossibile con [strumenti] al [data]".

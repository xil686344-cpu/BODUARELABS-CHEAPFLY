[🇬🇧 English](README.md) · 🇮🇹 **Italiano** · [🇪🇸 Español](README.es.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md)

# CHEAPFLY

Trova i voli lowbudget veri — anche quelli con scalo che costano meno —
e ti insegna tutti i trucchi onesti per pagare meno: aeroporti vicini,
date flessibili, biglietti separati, sorvegliati di prezzo.

![Demo di CHEAPFLY: mete economiche e trucchi](docs/demo-cheapfly-it.gif)

![Schermata risultati di CHEAPFLY](docs/screenshot-cheapfly-it.png)

## Come funziona

1. `cheapfly anywhere --frm MIL --date-from 2026-05-01 --date-to 2026-05-31` —
   mete reali più economiche (Ryanair, niente chiavi).
2. `cheapfly tricks --frm MIL --to BCN --date 2026-05-01 --flex 3` —
   scalo contro diretto, giorni economici, aeroporti vicini (chiavi Amadeus gratis).
3. `cheapfly watch add --frm MIL --to BCN --date … --target 60` — avvisi prezzo.
4. Regole oneste: `docs/WHERE_DATA.md`. Tutti i trucchi: `docs/TRICKS.md`.

## Le versioni

- **PC** (`pc/`): motore Python reale + CLI, testato in CI (mai rete nei test).
- **Android** (`android/`): vera chiamata Ryanair, stesso endpoint del PC.
- **iOS** (`ios/`): vera chiamata Ryanair, stesso endpoint del PC.

## Avvio rapido PC

    python -m venv .venv
    source .venv/bin/activate
    pip install -e "pc[dev]"
    cheapfly anywhere --frm MIL --date-from 2026-05-01 --date-to 2026-05-31
    # Amadeus (gratis): AMADEUS_KEY/AMADEUS_SECRET per le tradizionali

## Limiti onesti

I prezzi cambiano di ora in ora e nessuna API gratis copre tutte le compagnie:
CHEAPFLY fotografa il momento e ti dice quando. Niente hidden-city (vietato
dalle compagnie), niente scraping, niente numeri inventati.

## Monterey su Mac Pro 2013 (Trashcan): TIPS e WORKAROUND

Pensato per questo Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — Xeon 6-core, 64 GB di RAM, doppia AMD FirePro D500 — con macOS Monterey (12.x)**, l'ultimo macOS ufficiale per questa macchina. Catalina resta supportata: sotto trovi note aggiuntive per Monterey.

- **PC su Monterey**: `python -m venv .venv && source .venv/bin/activate && pip install -e "pc[dev]"` con Python python.org Intel; i test girano senza rete.
- **Android**: compila con Android Studio (versione che supporta ancora Monterey — include già Java/JBR, niente JDK da installare).
- **WORKAROUND iOS**: per `ios/` serve Xcode (max 14.2 su Monterey): ok per sideload personale, le API nuovissime mancano — in alternativa usa la versione `pc/`.

## Licenza

MIT — vedi `LICENSE`.

<p align="center">BoduareLabs ©</p>

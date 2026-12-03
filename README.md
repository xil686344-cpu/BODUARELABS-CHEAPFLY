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

## License

MIT — see `LICENSE`.

<p align="center">BoduareLabs ©</p>

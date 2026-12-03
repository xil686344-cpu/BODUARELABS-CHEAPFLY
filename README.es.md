[🇬🇧 English](README.md) · [🇮🇹 Italiano](README.it.md) · 🇪🇸 **Español** · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md)

# CHEAPFLY

Encuentra vuelos baratos reales — incluso los con escala que cuestan menos —
y te enseña todos los trucos honestos para pagar menos: aeropuertos cercanos,
fechas flexibles, billetes separados, alertas de precio.

![Demostración de CHEAPFLY: destinos baratos y trucos](docs/demo-cheapfly-es.gif)

![Pantalla de resultados de CHEAPFLY](docs/screenshot-cheapfly-es.png)

## Cómo funciona

1. `cheapfly anywhere --frm MIL --date-from 2026-05-01 --date-to 2026-05-31` —
   destinos reales más baratos (Ryanair, sin claves).
2. `cheapfly tricks --frm MIL --to BCN --date 2026-05-01 --flex 3` —
   escala contra directo, días baratos, aeropuertos cercanos (claves Amadeus gratis).
3. `cheapfly watch add --frm MIL --to BCN --date … --target 60` — alertas.
4. Reglas honestas: `docs/WHERE_DATA.md`. Todos los trucos: `docs/TRICKS.md`.

## Las versiones

- **PC** (`pc/`): motor Python real + CLI, probado en CI (sin red en tests).
- **Android** (`android/`): llamada Ryanair real, mismo endpoint que el PC.
- **iOS** (`ios/`): llamada Ryanair real, mismo endpoint que el PC.

## Inicio rápido en PC

    python -m venv .venv
    source .venv/bin/activate
    pip install -e "pc[dev]"
    cheapfly anywhere --frm MIL --date-from 2026-05-01 --date-to 2026-05-31
    # Amadeus (gratis): AMADEUS_KEY/AMADEUS_SECRET para tradicionales

## Límites honestos

Los precios cambian cada hora y ninguna API gratis cubre todas las aerolíneas:
CHEAPFLY fotografía el momento y te dice cuándo. Sin hidden-city (prohibido),
sin scraping, sin números inventados.

## Monterey en Mac Pro 2013 (Trashcan): TIPS y SOLUCIONES

Pensado para este Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — Xeon de 6 núcleos, 64 GB de RAM, doble AMD FirePro D500 — con macOS Monterey (12.x)**, el último macOS oficial para esta máquina. Catalina sigue siendo compatible: abajo hay notas adicionales para Monterey.

- **PC en Monterey**: `python -m venv .venv && source .venv/bin/activate && pip install -e "pc[dev]"` con Python Intel de python.org; los tests corren sin red.
- **Android**: compila con Android Studio (versión que aún soporte Monterey — ya trae Java/JBR, nada que instalar).
- **WORKAROUND iOS**: `ios/` necesita Xcode (máx. 14.2 en Monterey): vale para sideload personal, faltan las API más nuevas — si no, usa la versión `pc/`.

## Licencia

MIT — ver `LICENSE`.

<p align="center">BoduareLabs ©</p>

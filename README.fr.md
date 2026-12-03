[🇬🇧 English](README.md) · [🇮🇹 Italiano](README.it.md) · [🇪🇸 Español](README.es.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](README.de.md)

# CHEAPFLY

Trouve les vrais vols pas chers — y compris ceux avec escale qui coûtent
moins — et t'apprend toutes les astuces honnêtes pour payer moins : aéroports
voisins, dates flexibles, billets séparés, alertes de prix.

![Démo de CHEAPFLY : destinations pas chères et astuces](docs/demo-cheapfly-fr.gif)

![Écran de résultats de CHEAPFLY](docs/screenshot-cheapfly-fr.png)

## Fonctionnement

1. `cheapfly anywhere --frm MIL --date-from 2026-05-01 --date-to 2026-05-31` —
   destinations réelles les moins chères (Ryanair, sans clés).
2. `cheapfly tricks --frm MIL --to BCN --date 2026-05-01 --flex 3` —
   escale contre direct, jours pas chers, aéroports voisins (clés Amadeus gratuites).
3. `cheapfly watch add --frm MIL --to BCN --date … --target 60` — alertes.
4. Règles honnêtes : `docs/WHERE_DATA.md`. Toutes les astuces : `docs/TRICKS.md`.

## Les versions

- **PC** (`pc/`) : vrai moteur Python + CLI, testé en CI (jamais de réseau en tests).
- **Android** (`android/`) : vrai appel Ryanair, même endpoint que le PC.
- **iOS** (`ios/`) : vrai appel Ryanair, même endpoint que le PC.

## Démarrage rapide sur PC

    python -m venv .venv
    source .venv/bin/activate
    pip install -e "pc[dev]"
    cheapfly anywhere --frm MIL --date-from 2026-05-01 --date-to 2026-05-31
    # Amadeus (gratuit) : AMADEUS_KEY/AMADEUS_SECRET pour les classiques

## Limites honnêtes

Les prix changent d'heure en heure et aucune API gratuite ne couvre toutes
les compagnies : CHEAPFLY photographie l'instant et te dit quand. Pas de
hidden-city (interdit), pas de scraping, pas de chiffres inventés.

## Monterey sur Mac Pro 2013 (Trashcan) : TIPS et SOLUTIONS

Pensé pour ce Mac : **Mac Pro 2013 (MacPro6,1, Trashcan) — Xeon 6 cœurs, 64 Go de RAM, double AMD FirePro D500 — sous macOS Monterey (12.x)**, le dernier macOS officiel pour cette machine. Catalina reste pris en charge : ci-dessous des notes pour Monterey.

- **PC sur Monterey** : `python -m venv .venv && source .venv/bin/activate && pip install -e "pc[dev]"` avec Python Intel de python.org ; les tests tournent sans réseau.
- **Android** : compile avec Android Studio (version supportant encore Monterey — Java/JBR inclus, rien à installer).
- **WORKAROUND iOS** : `ios/` exige Xcode (max 14.2 sur Monterey) : OK pour sideload perso, les toutes dernières API manquent — sinon utilise la version `pc/`.

## Licence

MIT — voir `LICENSE`.

<p align="center">BoduareLabs ©</p>

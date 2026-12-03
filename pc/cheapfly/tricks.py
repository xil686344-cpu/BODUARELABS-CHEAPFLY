"""I trucchetti: pura logica su offerte vere. Mai hidden-city (vietato)."""

from dataclasses import dataclass

from .airports import nearby
from .providers import Offer


@dataclass
class Tip:
    title: str
    detail: str
    saving_pct: float = 0.0


def _pct(base: float, new: float) -> float:
    return round((base - new) / base * 100, 1) if base > 0 and new < base else 0.0


def compare_stops(direct: list[Offer], with_stops: list[Offer]) -> Tip | None:
    """Uno scalo conviene? Quanto risparmi davvero."""
    if not direct or not with_stops:
        return None
    d = min(o.price for o in direct)
    s = min(o.price for o in with_stops)
    pct = _pct(d, s)
    if pct <= 0:
        return Tip("Il diretto costa uguale o meno",
                   f"Diretto {d:.0f}€ contro {s:.0f}€ con scalo: prendi il diretto.",
                   0.0)
    best = min(with_stops, key=lambda o: o.price)
    return Tip(f"Scalо furbo: -{pct}%",
               f"{best.origin}→{best.destination} a {best.price:.0f}€ invece di "
               f"{d:.0f}€ diretti ({best.airline or 'low-cost'}).",
               pct)


def nearby_tip(code: str, prices: dict[str, float]) -> Tip | None:
    """Stessa citta', altro aeroporto: chi costa meno?"""
    try:
        alts = nearby(code)
    except ValueError:
        return None
    known = {a: p for a, p in prices.items() if a in alts}
    if len(known) < 2:
        return None
    cheap = min(known, key=lambda a: known[a])
    pricey = max(known, key=lambda a: known[a])
    pct = _pct(known[pricey], known[cheap])
    if pct <= 0:
        return None
    return Tip(f"Altro aeroporto: -{pct}%",
               f"Parti da {cheap} ({known[cheap]:.0f}€) invece che da "
               f"{pricey} ({known[pricey]:.0f}€): stessa zona, bus-navetta.",
               pct)


def flex_tip(daily: dict[str, float]) -> Tip | None:
    """±giorni: il giorno piu' economico vince."""
    if len(daily) < 2:
        return None
    cheap_day = min(daily, key=lambda d: daily[d])
    pricey_day = max(daily, key=lambda d: daily[d])
    pct = _pct(daily[pricey_day], daily[cheap_day])
    if pct <= 0:
        return None
    return Tip(f"Data flessibile: -{pct}%",
               f"Il {cheap_day} ({daily[cheap_day]:.0f}€) contro il "
               f"{pricey_day} ({daily[pricey_day]:.0f}€). Spostati di un giorno.",
               pct)


def split_tip(roundtrip: float, out_price: float, back_price: float) -> Tip | None:
    """Due sole andata (anche compagnie diverse) vs andata+ritorno."""
    if roundtrip <= 0:
        return None
    pct = _pct(roundtrip, out_price + back_price)
    if pct <= 0:
        return None
    return Tip(f"Biglietti separati: -{pct}%",
               f"Andata {out_price:.0f}€ + ritorno {back_price:.0f}€ = "
               f"{out_price + back_price:.0f}€ contro {roundtrip:.0f}€ insieme.",
               pct)


def rank(tips: list[Tip | None]) -> list[Tip]:
    """Solo consigli veri, dal risparmio maggiore."""
    return sorted([t for t in tips if t is not None and t.saving_pct > 0],
                  key=lambda t: t.saving_pct, reverse=True)

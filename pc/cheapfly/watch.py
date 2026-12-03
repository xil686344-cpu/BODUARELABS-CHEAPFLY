"""Sorvegliati: prezzo obiettivo per tratta, controllo in locale."""

import json
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class Watch:
    origin: str
    destination: str
    date: str
    target: float


class Watchlist:
    def __init__(self, file: Path):
        self.file = Path(file)
        self.items: list[Watch] = []
        self.load()

    def load(self) -> None:
        if self.file.is_file():
            try:
                self.items = [Watch(**w) for w in
                              json.loads(self.file.read_text(encoding="utf-8"))]
            except (ValueError, TypeError):
                self.items = []

    def save(self) -> None:
        self.file.parent.mkdir(parents=True, exist_ok=True)
        self.file.write_text(json.dumps([asdict(w) for w in self.items],
                                       ensure_ascii=False, indent=1), "utf-8")

    def add(self, w: Watch) -> None:
        self.items = [x for x in self.items if not (
            x.origin == w.origin and x.destination == w.destination
            and x.date == w.date)]
        self.items.append(w)
        self.save()

    def check(self, prices: dict[tuple[str, str, str], float]) -> list[str]:
        """Ritorna gli avvisi 'sotto obiettivo' (confronta tu i prezzi live)."""
        hits = []
        for w in self.items:
            p = prices.get((w.origin, w.destination, w.date))
            if p is not None and p <= w.target:
                hits.append(f"✈ {w.origin}→{w.destination} {w.date}: "
                            f"{p:.0f}€ ≤ obiettivo {w.target:.0f}€ — PRENDILO")
        return hits

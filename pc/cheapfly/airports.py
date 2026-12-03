"""Aeroporti vicini e nomi citta'. Dati statici, niente rete."""

import json
from pathlib import Path

_DB = json.loads((Path(__file__).resolve().parent.parent.parent /
                  "shared" / "airports.json").read_text(encoding="utf-8"))


def nearby(code: str) -> list[str]:
    """Tutti gli aeroporti intercambiabili con `code` (se stesso incluso)."""
    c = code.strip().upper()
    if c in _DB["groups"]:
        return list(_DB["groups"][c])
    if c in _DB["airports"]:
        for g in _DB["groups"].values():
            if c in g:
                return list(g)
        return [c]
    raise ValueError(f"Aeroporto sconosciuto: {code} (prova MIL, ROM, LON, PAR…)")


def city(code: str) -> str:
    c = code.strip().upper()
    if c in _DB["airports"]:
        return _DB["airports"][c]["city"]
    return c

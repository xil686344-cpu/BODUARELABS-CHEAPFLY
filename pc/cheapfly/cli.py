"""CLI: cheapfly anywhere/search/tricks/watch. Prezzi veri, trucchi onesti."""

import argparse
import datetime as dt
import os
from pathlib import Path

from cheapfly import airports, providers, tricks, watch as W

HOME = Path.home() / ".cheapfly"


def _env() -> tuple[str, str]:
    return (os.environ.get("AMADEUS_KEY", ""),
            os.environ.get("AMADEUS_SECRET", ""))


def cmd_anywhere(args: argparse.Namespace) -> int:
    fr = args.frm.strip().upper()
    try:
        offers = providers.ryanair_anywhere(fr, args.date_from, args.date_to)
    except (RuntimeError, OSError) as e:
        print("KO:", e)
        return 1
    if not offers:
        print("Niente da", fr, "in quelle date.")
        return 0
    for o in offers[: args.top]:
        print(f"{o.price:6.0f}€  {o.origin}→{o.destination}  {o.date}  {o.airline}")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    cid, sec = _env()
    if not cid or not sec:
        print("Ricerca compagnie tradizionali: servono AMADEUS_KEY/AMADEUS_SECRET "
              "(gratis, developers.amadeus.com, ambiente test).")
        print("Intanto: cheapfly anywhere --frm MIL --date-from … --date-to …")
        return 2
    try:
        offers = providers.amadeus_search(args.frm, args.to, args.date,
                                          client_id=cid, client_secret=sec)
    except (RuntimeError, OSError) as e:
        print("KO:", e)
        return 1
    for o in offers[: args.top]:
        stops = "diretto" if o.stops == 0 else f"{o.stops} scalo/i"
        print(f"{o.price:7.0f}€  {o.airline}  {stops}")
    return 0


def cmd_tricks(args: argparse.Namespace) -> int:
    fr, to, day = args.frm.upper(), args.to.upper(), args.date
    cid, sec = _env()
    tips: list = []
    if cid and sec:
        try:
            all_in = providers.amadeus_search(fr, to, day, client_id=cid,
                                               client_secret=sec)
            tips.append(tricks.compare_stops(
                [o for o in all_in if o.stops == 0],
                [o for o in all_in if o.stops > 0]))
        except (RuntimeError, OSError) as e:
            print("Amadeus KO:", e)
    else:
        print("(Trucco scali: serve Amadeus per diretto-vs-scali. "
              "Gli altri trucchi girano lo stesso.)")
    if args.flex > 0 and cid and sec:
        daily = {}
        for d in range(-args.flex, args.flex + 1):
            dd = (dt.date.fromisoformat(day) + dt.timedelta(days=d)).isoformat()
            try:
                oo = providers.amadeus_search(fr, to, dd, client_id=cid,
                                               client_secret=sec)
                if oo:
                    daily[dd] = oo[0].price
            except (RuntimeError, OSError):
                pass
        tips.append(tricks.flex_tip(daily))
    if args.nearby:
        print(f"(Aeroporti vicini a {fr}: {', '.join(airports.nearby(fr))} — "
              "confronta i prezzi con search su ognuno.)")
    for t in tricks.rank(tips):
        print(f"• {t.title}\n  {t.detail}")
    if not tricks.rank(tips):
        print("Nessun trucco applicabile oggi. Prova altre date con --flex 3.")
    return 0


def cmd_watch(args: argparse.Namespace) -> int:
    wl = W.Watchlist(HOME / "watch.json")
    if args.op == "add":
        wl.add(W.Watch(args.frm.upper(), args.to.upper(), args.date, args.target))
        print("Sorvegliato:", args.frm.upper(), "→", args.to.upper(), args.date,
              "sotto", f"{args.target:.0f}€")
    elif args.op == "list":
        for w in wl.items:
            print(f"{w.origin}→{w.destination} {w.date} ≤ {w.target:.0f}€")
        if not wl.items:
            print("Nessun sorvegliato.")
    return 0


def main() -> None:
    ap = argparse.ArgumentParser(prog="cheapfly",
                                 description="Cheapfly: voli lowbudget veri + trucchi onesti.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("anywhere", help="dove si vola spendendo poco (Ryanair, no chiavi)")
    a.add_argument("--frm", required=True)
    a.add_argument("--date-from", required=True)
    a.add_argument("--date-to", required=True)
    a.add_argument("--top", type=int, default=15)
    a.set_defaults(fn=cmd_anywhere)
    s = sub.add_parser("search", help="tutte le compagnie (serve Amadeus gratis)")
    s.add_argument("--frm", required=True)
    s.add_argument("--to", required=True)
    s.add_argument("--date", required=True)
    s.add_argument("--top", type=int, default=10)
    s.set_defaults(fn=cmd_search)
    t = sub.add_parser("tricks", help="scali, date flessibili, aeroporti vicini")
    t.add_argument("--frm", required=True)
    t.add_argument("--to", required=True)
    t.add_argument("--date", required=True)
    t.add_argument("--flex", type=int, default=0)
    t.add_argument("--nearby", action="store_true")
    t.set_defaults(fn=cmd_tricks)
    w = sub.add_parser("watch", help="avvisi di prezzo locali")
    w.add_argument("op", choices=["add", "list"])
    w.add_argument("--frm", default="")
    w.add_argument("--to", default="")
    w.add_argument("--date", default="")
    w.add_argument("--target", type=float, default=0)
    w.set_defaults(fn=cmd_watch)
    args = ap.parse_args()
    raise SystemExit(args.fn(args))

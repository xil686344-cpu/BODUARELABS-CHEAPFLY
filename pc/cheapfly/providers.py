"""Offerte volo + provider reali (Ryanair senza chiavi, Amadeus con chiavi gratis)."""

import json
import urllib.parse
import urllib.request
from dataclasses import dataclass, field


@dataclass
class Offer:
    origin: str
    destination: str
    date: str          # YYYY-MM-DD
    price: float
    currency: str = "EUR"
    stops: int = 0
    airline: str = ""
    link: str = ""
    extra: dict = field(default_factory=dict)


def _get(url: str, headers: dict | None = None, timeout: int = 25) -> bytes:
    req = urllib.request.Request(url, headers=headers or
                                 {"User-Agent": "cheapfly/0.1"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def _post(url: str, data: bytes, headers: dict, timeout: int = 25) -> bytes:
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def ryanair_anywhere(departure: str, date_from: str, date_to: str,
                     fetcher=_get) -> list[Offer]:
    """Destinazioni piu' economiche da `departure` (API pubblica, niente chiavi).

    Endpoint non documentato: se Ryanair lo cambia, errore chiaro e niente bugie.
    """
    dep = departure.strip().upper()
    q = urllib.parse.urlencode({
        "departureAirportIataCode": dep, "language": "en", "limit": 32,
        "market": "en-gb", "offset": 0,
        "outboundDepartureDateFrom": date_from,
        "outboundDepartureDateTo": date_to,
    })
    raw = json.loads(fetcher(
        "https://api.ryanair.com/farefinder/3/oneWayFares?" + q).decode("utf-8"))
    fares = raw.get("fares") or []
    if not isinstance(fares, list):
        raise RuntimeError("Risposta Ryanair illeggibile (API cambiata?).")
    out: list[Offer] = []
    for f in fares:
        try:
            arr = (f.get("arrivalAirport") or {}).get("iataCode", "")
            dep_ap = (f.get("departureAirport") or {}).get("iataCode", dep)
            ob = f.get("outbound") or {}
            price = ob.get("price") or (ob.get("fares") or [{}])[0].get("amount")
            day = (ob.get("departureDate") or "")[:10]
            if not arr or price is None:
                continue
            out.append(Offer(dep_ap, arr, day or date_from, float(price),
                             airline="Ryanair",
                             link=f"https://www.ryanair.com/it/it/trip/flights/{dep_ap.lower()}-{arr.lower()}"))
        except (TypeError, ValueError, IndexError):
            continue
    return sorted(out, key=lambda o: o.price)


def amadeus_token(client_id: str, client_secret: str) -> str:
    body = urllib.parse.urlencode({
        "grant_type": "client_credentials",
        "client_id": client_id, "client_secret": client_secret}).encode()
    raw = _post("https://test.api.amadeus.com/v1/security/oauth2/token",
                body, {"Content-Type": "application/x-www-form-urlencoded"})
    return json.loads(raw.decode("utf-8"))["access_token"]


def amadeus_search(origin: str, destination: str, date: str, adults: int = 1,
                   client_id: str = "", client_secret: str = "",
                   fetcher=_get) -> list[Offer]:
    """Tutte le compagnie via Amadeus (ambiente test gratis, serve signup)."""
    if not client_id or not client_secret:
        raise RuntimeError("Amadeus richiede AMADEUS_KEY/AMADEUS_SECRET gratis "
                           "(developers.amadeus.com). Senza: usa Ryanair o i trucchi.")
    token = amadeus_token(client_id, client_secret)
    q = urllib.parse.urlencode({
        "originLocationCode": origin.strip().upper(),
        "destinationLocationCode": destination.strip().upper(),
        "departureDate": date, "adults": adults, "max": 30,
        "currencyCode": "EUR",
    })
    raw = json.loads(fetcher(
        "https://test.api.amadeus.com/v2/shopping/flight-offers?" + q,
        headers={"Authorization": f"Bearer {token}"}).decode("utf-8"))
    out: list[Offer] = []
    for o in raw.get("data", []):
        try:
            price = float(o["price"]["total"])
            segs = o["itineraries"][0]["segments"]
            stops = max(0, len(segs) - 1)
            airline = segs[0].get("carrierCode", "")
            out.append(Offer(origin.strip().upper(), destination.strip().upper(),
                             date, price, o["price"].get("currency", "EUR"),
                             stops, airline))
        except (KeyError, TypeError, ValueError, IndexError):
            continue
    return sorted(out, key=lambda x: x.price)

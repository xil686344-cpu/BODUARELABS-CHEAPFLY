import json

from cheapfly import airports, providers, tricks, watch as W


def test_nearby_groups():
    assert airports.nearby("MIL") == ["MXP", "LIN", "BGO"]
    assert airports.nearby("mxp") == ["MXP", "LIN", "BGO"]
    assert airports.nearby("BCN") == ["BCN"]
    try:
        airports.nearby("XXX")
    except ValueError:
        pass
    else:
        raise AssertionError("doveva fallire")


def fake_ryanair(url: str, headers=None, timeout=25) -> bytes:
    assert "farefinder" in url and "MXP" in url
    return json.dumps({"fares": [
        {"departureAirport": {"iataCode": "MXP"},
         "arrivalAirport": {"iataCode": "BCN"},
         "outbound": {"departureDate": "2026-05-01T06:00:00",
                      "fares": [{"amount": 24.99}]}},
        {"departureAirport": {"iataCode": "MXP"},
         "arrivalAirport": {"iataCode": "MAD"},
         "outbound": {"departureDate": "2026-05-02T06:00:00",
                      "price": 19.99}},
        {"departureAirport": {"iataCode": "MXP"},
         "arrivalAirport": {"iataCode": ""},
         "outbound": {"fares": [{"amount": 9.99}]}},
    ]}).decode().encode()


def test_ryanair_parses_both_price_shapes():
    offers = providers.ryanair_anywhere("mxp", "2026-05-01", "2026-05-31",
                                        fetcher=fake_ryanair)
    assert [(o.destination, o.price) for o in offers] == [("MAD", 19.99),
                                                          ("BCN", 24.99)]


def test_compare_stops_and_rank():
    from cheapfly.providers import Offer
    d = [Offer("MIL", "BCN", "2026-05-01", 120.0)]
    s = [Offer("MIL", "BCN", "2026-05-01", 74.0, stops=1, airline="W6")]
    tip = tricks.compare_stops(d, s)
    assert tip is not None and tip.saving_pct == 38.3
    assert tricks.rank([None, tip]) == [tip]
    assert tricks.compare_stops(d, d).saving_pct == 0.0


def test_nearby_flex_split_tips():
    t = tricks.nearby_tip("MIL", {"MXP": 90.0, "LIN": 54.0, "BGO": 80.0})
    assert t is not None and "LIN" in t.detail
    f = tricks.flex_tip({"2026-05-01": 120.0, "2026-05-02": 69.0})
    assert f is not None and "2026-05-02" in f.detail
    sp = tricks.split_tip(200.0, 79.0, 89.0)
    assert sp is not None and sp.saving_pct == 16.0
    assert tricks.split_tip(100.0, 79.0, 89.0) is None


def test_watch_add_check(tmp_path):
    wl = W.Watchlist(tmp_path / "w.json")
    wl.add(W.Watch("MIL", "BCN", "2026-05-01", 70.0))
    hits = wl.check({("MIL", "BCN", "2026-05-01"): 59.0,
                     ("MIL", "MAD", "2026-05-01"): 10.0})
    assert len(hits) == 1 and "59€" in hits[0]
    assert wl.check({("MIL", "BCN", "2026-05-01"): 99.0}) == []
    wl2 = W.Watchlist(tmp_path / "w.json")
    assert len(wl2.items) == 1

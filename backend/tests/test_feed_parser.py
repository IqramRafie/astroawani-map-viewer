from app.services.geocoder import locate
from app.services.feedparser import extract_coords


class Entry(dict):
    __getattr__ = dict.__getitem__

def test_geo_tags():
    assert extract_coords(Entry(geo_lat="3.1", geo_long="101.6")) == (3.1, 101.6)

def test_georss_order_is_flipped():
    assert extract_coords(Entry(where={"coordinates": (101.6, 3.1)})) == (3.1, 101.6)

def test_no_location():
    assert extract_coords(Entry(title="x")) is None

def test_locate_prefers_title_over_summary():
    place, _ = locate("Banjir di Kelantan", "Mangsa dipindahkan ke Johor")
    assert place == "Kelantan"

def test_locate_matches_full_city_name():
    place, coords = locate("Kes dikesan di Kuala Lumpur")
    assert place == "Kuala Lumpur"
    assert coords == (3.1390, 101.6869)

def test_locate_is_case_insensitive_and_canonical():
    place, _ = locate("polis tahan suspek di PENANG")
    assert place == "Penang"

def test_locate_returns_none_without_place():
    assert locate("Pindaan Akta 800", "Wanita kembali bekerja") is None
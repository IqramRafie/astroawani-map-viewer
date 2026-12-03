import re

# Approximate centres of states and major towns: (lat, lon)
GAZETTEER = {
    # Federal territories
    "Kuala Lumpur": (3.1390, 101.6869),
    "Putrajaya": (2.9264, 101.6964),
    "Labuan": (5.2831, 115.2308),
    # States
    "Johor": (1.9, 103.3),
    "Kedah": (6.1, 100.4),
    "Kelantan": (5.5, 102.0),
    "Melaka": (2.1896, 102.2501),
    "Malacca": (2.1896, 102.2501),
    "Negeri Sembilan": (2.7258, 101.9424),
    "Pahang": (3.9, 102.6),
    "Perak": (4.7, 101.0),
    "Perlis": (6.4449, 100.2048),
    "Pulau Pinang": (5.4164, 100.3327),
    "Penang": (5.4164, 100.3327),
    "Sabah": (5.2, 117.0),
    "Sarawak": (2.5, 113.0),
    "Selangor": (3.0738, 101.5183),
    "Terengganu": (5.3117, 103.1324),
    # Cities and towns
    "Johor Bahru": (1.4927, 103.7414),
    "Iskandar Puteri": (1.4207, 103.6419),
    "Batu Pahat": (1.8548, 102.9325),
    "Muar": (2.0442, 102.5689),
    "Kluang": (2.0301, 103.3185),
    "Alor Setar": (6.1248, 100.3678),
    "Langkawi": (6.35, 99.8),
    "Kota Bharu": (6.1254, 102.2381),
    "Seremban": (2.7297, 101.9381),
    "Kuantan": (3.8077, 103.3260),
    "Cameron Highlands": (4.4717, 101.3800),
    "Ipoh": (4.5975, 101.0901),
    "Kangar": (6.4414, 100.1986),
    "George Town": (5.4141, 100.3288),
    "Shah Alam": (3.0733, 101.5185),
    "Petaling Jaya": (3.1073, 101.6067),
    "Klang": (3.0449, 101.4455),
    "Subang Jaya": (3.0565, 101.5851),
    "Cyberjaya": (2.9213, 101.6559),
    "Kota Kinabalu": (5.9804, 116.0735),
    "Sandakan": (5.8394, 118.1172),
    "Tawau": (4.2448, 117.8911),
    "Kuching": (1.5533, 110.3593),
    "Miri": (4.3995, 113.9914),
    "Sibu": (2.2870, 111.8300),
    "Bintulu": (3.1712, 113.0419),
    "Kuala Terengganu": (5.3302, 103.1408),
}

_LOOKUP = {name.lower(): (name, coords) for name, coords in GAZETTEER.items()}

# Longest names first, so "Kuala Lumpur" wins over any shorter overlap
_PATTERN = re.compile(
    r"\b(" + "|".join(re.escape(n) for n in sorted(GAZETTEER, key=len, reverse=True)) + r")\b",
    re.IGNORECASE,
)

def locate(*texts):
    """Return (place_name, (lat, lon)) from the first text containing a known place, else None.
    Pass the most important text first (title before summary)."""
    for text in texts:
        if not text:
            continue
        m = _PATTERN.search(text)
        if m:
            return _LOOKUP[m.group(1).lower()]
    return None
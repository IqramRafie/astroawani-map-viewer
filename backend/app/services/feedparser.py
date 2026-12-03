import feedparser
from .geocoder import locate

def extract_coords(entry):
    """Native coordinates if the feed has them: geo:lat/long or georss:point."""
    if "geo_lat" in entry and "geo_long" in entry:
        return float(entry.geo_lat), float(entry.geo_long)
    if "where" in entry:
        lon, lat = entry.where["coordinates"]  # GeoJSON order is lon, lat
        return lat, lon
    return None

def resolve_location(entry):
    """Return (place_name_or_None, (lat, lon)) or None."""
    coords = extract_coords(entry)
    if coords:
        return None, coords
    return locate(entry.get("title"), entry.get("summary"))

def fetch_items(url: str) -> list[dict]:
    items = []
    for e in feedparser.parse(url).entries:
        loc = resolve_location(e)
        if not loc:
            continue
        place, (lat, lon) = loc
        items.append({
            "id": e.get("id") or e.get("link"),
            "title": e.get("title", ""),
            "summary": e.get("summary", ""),
            "link": e.get("link"),
            "published": e.get("published"),
            "place": place,
            "lat": lat,
            "lon": lon,
        })
    return items
import json
import os


class Config:
    RSS_URLS = json.loads(os.getenv("FEED_URLS", "{}"))
    CACHE_TTL = int(os.getenv("CACHE_TTL", 300))
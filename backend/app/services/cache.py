import threading
import time

class TTLCache:
    def __init__(self, ttl: int):
        self.ttl = ttl
        self._store = {}  # key -> (timestamp, value)
        self._lock = threading.Lock()

    def get(self, key, loader):
        with self._lock:
            hit = self._store.get(key)
            if hit and time.time() - hit[0] <= self.ttl:
                return hit[1]
            value = loader()
            self._store[key] = (time.time(), value)
            return value
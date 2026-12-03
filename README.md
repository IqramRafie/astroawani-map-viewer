# Astro Awani Map Viewer

Browse Astro Awani news by category on an interactive map. Each article is pinned to the Malaysian state or city it mentions.

- **Backend:** Flask JSON API (feed fetching, place matching, caching)
- **Frontend:** React + Vite + Leaflet (`react-leaflet`)
- **Tooling:** [uv](https://docs.astral.sh/uv/) for Python, [just](https://github.com/casey/just) for commands

## How it works

Astro Awani's RSS feeds carry no coordinates, so the backend finds a place name in each article's title (then summary) and looks it up in a local gazetteer of Malaysian states and cities (`backend/app/services/geocoder.py`). Articles that mention no known place are skipped and don't appear on the map.

Feeds are cached in memory per category (default 5 minutes), so the upstream feed isn't hit on every request.

## Requirements

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)
- Node.js 20+
- [just](https://github.com/casey/just): `uv tool install rust-just`

## Setup

```bash
# Python deps
cd backend && uv sync && cd ..

# JS deps
cd frontend && npm install && cd ..

# Config
cp backend/.env.example backend/.env
```

On Windows PowerShell, use `Copy-Item backend/.env.example backend/.env` instead of `cp`.

`just setup` does all of the above in one go.

## Run

```bash
just dev
```

Open <http://localhost:5173>. Vite proxies `/api` to Flask on port 5000.

| Command      | What it does                                          |
| ------------ | ----------------------------------------------------- |
| `just dev`   | API and frontend together                             |
| `just api`   | Flask API only, <http://127.0.0.1:5000>               |
| `just web`   | Vite dev server only, <http://localhost:5173>         |
| `just test`  | Backend tests                                         |
| `just build` | Production build of the frontend (`frontend/dist`)    |

On Windows, `just dev` opens the API in a second PowerShell window. On Linux/WSL, both run in one terminal and Ctrl+C stops both. If you hit trouble, run `just api` and `just web` in two terminals.

## Configuration

`backend/.env`:

```dotenv
RSS_URLS='{"Terkini": "https://www.astroawani.com/rss/latest/public", "Malaysia": "https://www.astroawani.com/rss/national/public"}'
CACHE_TTL=300
```

- `RSS_URLS` is a JSON object of `category name: feed URL`. Keep it on **one line**, wrapped in single quotes. Key order is the tab order in the UI.
- `CACHE_TTL` is the cache lifetime in seconds.
- Restart the API after editing `.env`. The Flask reloader doesn't watch it.

## API

| Endpoint                     | Returns                                                         |
| ---------------------------- | --------------------------------------------------------------- |
| `GET /api/categories`        | List of category names                                          |
| `GET /api/items?category=X`  | Articles for category `X` that could be placed on the map       |

The client sends only a category *name*. The server maps it to a feed URL, so the API can't be used to fetch arbitrary URLs.

Each item:

```json
{
  "id": "948428",
  "title": "...",
  "summary": "...",
  "link": "https://www.astroawani.com/...",
  "published": "Thu, 03 Dec 2026 18:00:59 +0800",
  "place": "Selangor",
  "lat": 3.0738,
  "lon": 101.5183
}
```

## Project structure

```
.
├── justfile
├── backend/
│   ├── run.py                    # app entry point
│   ├── pyproject.toml
│   ├── .env.example
│   ├── app/
│   │   ├── __init__.py           # app factory
│   │   ├── config.py             # env-driven settings
│   │   ├── routes.py             # /api/categories, /api/items
│   │   └── services/
│   │       ├── cache.py          # thread-safe TTL cache, keyed per category
│   │       ├── feed_parser.py    # RSS -> normalised items
│   │       └── geocoder.py       # place-name gazetteer + matcher
│   └── tests/
└── frontend/
    └── src/
        ├── App.jsx
        ├── api/items.js
        ├── hooks/                # useCategories, useItems
        └── components/           # CategoryTabs, FeedMap
```

## Tests

```bash
just test
```

## Extending

- **More places:** add entries to `GAZETTEER` in `backend/app/services/geocoder.py`. It's a plain `name: (lat, lon)` dict.
- **More categories:** add them to `RSS_URLS` in `.env`.
- **A feed with real coordinates:** `feed_parser.py` already uses `geo:lat`/`geo:long` and `georss:point` when present, and only falls back to the gazetteer otherwise.

## Known limitations

- Pins are at state or city centres, not street level, and articles for the same place stack on one point.
- Only Malaysian places are in the gazetteer, so the international category ("Dunia") will mostly be empty.
- Matching is by place name only, so a name that appears in an unrelated context can produce a wrong pin.
- The cache is in-process. With multiple server workers, each keeps its own.

## Notes for Windows and WSL

- If you switch between Windows and WSL, recreate `.venv` and `node_modules` on the side you're using (`uv sync`, `npm install`). They aren't portable between the two.
- In WSL, keep the repo in the Linux filesystem (`~/projects/...`), not under `/mnt/c` or `/mnt/e`, for much faster installs and reloads.

## Credits

News content belongs to [Astro Awani](https://www.astroawani.com). Map tiles are from OpenStreetMap contributors.

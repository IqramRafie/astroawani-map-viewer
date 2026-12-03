set windows-shell := ["powershell.exe", "-NoLogo", "-NoProfile", "-Command"]

default:
    @just --list

# Flask API on :5000
[working-directory: 'backend']
api:
    uv run flask --app run:app run --debug --port 5000

# Vite on :5173
[working-directory: 'frontend']
web:
    npm run dev

[working-directory: 'backend']
test:
    uv run pytest -q

[working-directory: 'frontend']
build:
    npm run build

# --- first-time install (optional, you've already done this) ---
[working-directory: 'backend']
setup-api:
    uv sync

[working-directory: 'frontend']
setup-web:
    npm install

[windows]
env:
    if (-not (Test-Path backend/.env)) { Copy-Item backend/.env.example backend/.env }

[unix]
env:
    [ -f backend/.env ] || cp backend/.env.example backend/.env

setup: setup-api setup-web env

# --- run both ---
# Windows: API opens in a second window, Vite runs here
[windows]
dev:
    Start-Process powershell -ArgumentList '-NoExit','-Command','just api'
    just web

# Linux/WSL: both in one terminal, Ctrl+C stops both
[unix]
dev:
    #!/usr/bin/env bash
    set -euo pipefail
    trap 'kill 0' EXIT
    just api &
    just web &
    wait
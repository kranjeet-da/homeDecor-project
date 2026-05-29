#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

# Require python3
if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 not found. Install Python 3 and retry."
  exit 1
fi

# create venv if missing
if [ ! -d ".venv" ]; then
  python3 -m venv .venv
fi

# activate venv
# shellcheck disable=SC1091
. .venv/bin/activate

pip install --upgrade pip
if [ -f "requirements.txt" ]; then
  pip install -r requirements.txt
fi

# Ensure FastAPI and uvicorn are installed (requirements.txt may already include them)
pip install "fastapi" "uvicorn[standard]" --no-input

# If no obvious entrypoint exists, create a minimal FastAPI app so the backend runs
if [ ! -f "main.py" ] && [ ! -f "app.py" ] && [ ! -f "server.py" ]; then
  cat > main.py <<'PY'
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Decor Ideas API (dev)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For dev only; restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SAMPLE_IDEAS = [
    {"id": "1", "title": "Cozy Minimal Living Room", "description": "Neutral tones, warm lighting, layered textures."},
    {"id": "2", "title": "Scandinavian Bedroom", "description": "Light wood, clean lines, minimal clutter."},
]

@app.get("/api/v1/ideas")
async def list_ideas():
    return SAMPLE_IDEAS

@app.get("/api/v1/ideas/{idea_id}")
async def get_idea(idea_id: str):
    for i in SAMPLE_IDEAS:
        if i["id"] == idea_id:
            return i
    raise HTTPException(status_code=404, detail="Idea not found")
PY
  echo "Created minimal main.py (FastAPI) for development."
fi

# Choose entry file
if [ -f "main.py" ]; then
  ENTRY="main:app"
elif [ -f "app.py" ]; then
  ENTRY="app:app"
elif [ -f "server.py" ]; then
  ENTRY="server:app"
else
  echo "No entrypoint found after checks. Create main.py manually."
  exit 1
fi

echo "Starting uvicorn ($ENTRY) on port 8000..."
exec uvicorn "$ENTRY" --reload --port 8000 --host 0.0.0.0

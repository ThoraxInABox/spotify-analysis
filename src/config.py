from pathlib import Path
import os

from dotenv import load_dotenv

# Repo root = one level above the src/ folder
ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")


def _path(var, default):
    """Read a path from .env. Relative paths are resolved from the repo root."""
    p = Path(os.getenv(var, default))
    if p.is_absolute():
        return p
    return ROOT / p


# Spotify credentials
SPOTIFY_CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
SPOTIFY_CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")
SPOTIFY_REDIRECT_URI = os.getenv("SPOTIFY_REDIRECT_URI", "http://127.0.0.1:8888/callback")
SPOTIFY_CACHE_PATH = ROOT / ".cache"

# Data locations
DATA_RAW_DIR = _path("DATA_RAW_DIR", "data/raw")
DATA_PROCESSED_DIR = _path("DATA_PROCESSED_DIR", "data/processed")
DATA_SAMPLE_DIR = _path("DATA_SAMPLE_DIR", "data/sample")

# Stop early with a clear message if credentials are missing
if not SPOTIFY_CLIENT_ID or not SPOTIFY_CLIENT_SECRET:
    raise RuntimeError(
        "Missing Spotify credentials. "
        "Fill in SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET in the .env file in the repo root."
    )


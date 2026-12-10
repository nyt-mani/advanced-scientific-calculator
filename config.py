"""Application configuration and defaults."""
from pathlib import Path

APP_NAME = "Advanced Scientific Calculator"
DEVELOPER = "Inam Ur Rehman"
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
HISTORY_FILE = DATA_DIR / "history.json"
SETTINGS_FILE = DATA_DIR / "settings.json"

DEFAULT_SETTINGS = {
    "theme": "dark",
    "angle_mode": "DEG",
    "precision": 12,
    "graph_points": 500,
}
COLORS = {
    "dark": {
        "bg": "#111318", "panel": "#1A1D24", "button": "#252A34",
        "button_hover": "#343C4B", "accent": "#4F8CFF", "text": "#FFFFFF",
        "muted": "#A0A7B4", "error": "#FF5252", "success": "#4CAF50",
        "entry": "#0D1015", "border": "#303744",
    },
    "light": {
        "bg": "#F2F4F8", "panel": "#FFFFFF", "button": "#E5E9F0",
        "button_hover": "#D6DDE8", "accent": "#2868D7", "text": "#172033",
        "muted": "#647086", "error": "#D93445", "success": "#218838",
        "entry": "#FFFFFF", "border": "#D5DBE5",
    },
}

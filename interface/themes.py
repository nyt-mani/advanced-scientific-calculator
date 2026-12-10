"""Theme helpers."""
from config import COLORS
def palette(theme): return COLORS.get(theme, COLORS["dark"])

import sys
from pathlib import Path


def resource_path(relative_path: str) -> Path:
    """Resolve path relative to app root (works in source and PyInstaller)."""
    if getattr(sys, 'frozen', False):
        return Path(sys._MEIPASS) / relative_path
    return Path(__file__).resolve().parent / relative_path
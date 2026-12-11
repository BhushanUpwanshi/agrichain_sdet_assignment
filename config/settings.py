from dataclasses import dataclass
from pathlib import Path
import yaml

SETTINGS_FILE = Path(__file__).parent / "settings.yaml"

@dataclass(frozen=True)
class Settings:
    browser: str
    headless: bool
    explicit_wait: int
    window_width: int
    window_height: int

def load_settings(browser: str | None = None, headless: bool | None = None) -> Settings:
    data = yaml.safe_load(SETTINGS_FILE.read_text(encoding="utf-8"))

    return Settings(
        browser=browser or data["browser"],
        headless=data["headless"] if headless is None else headless,
        explicit_wait=data["explicit_wait"],
        window_width=data["window"]["width"],
        window_height=data["window"]["height"],
    )
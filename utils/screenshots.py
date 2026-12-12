import re
from pathlib import Path

SCREENSHOT_DIR = Path(__file__).parents[1] / "reports" / "screenshots"

def save_screenshot(driver, test_name: str) -> Path:
    safe_name = re.sub(r"[^\w.-]","_", test_name)[:150]
    SCREENSHOT_DIR.mkdir(parents=True,exist_ok=True)
    path = SCREENSHOT_DIR / f"{safe_name}.png"
    driver.save_screenshot(str(path))
    return path
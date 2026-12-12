import pytest
from config.settings import load_settings
from drivers.driver_factory import create_driver
from mock_site.server import start_server
from pathlib import Path
from utils.screenshots import save_screenshot
import pytest_html

ROOT = Path(__file__).parent

pytest_plugins = [
    "tests.ui.step_defs.common_steps",
    "tests.ui.step_defs.longest_substring_steps",
]

def pytest_addoption(parser):
    parser.addoption("--browser", default=None, help="chrome or firefox(overrides settings.yaml)")
    parser.addoption("--headless", choices=["true","false"], default=None, help="true or false (overrides settings.yaml)")

def pytest_configure(config):
    #Registring @tags from feature files
    tags = set()
    for feature in (ROOT / "features").rglob("*.feature"):
        for line in feature.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith("@"):
                tags.update(tag.lstrip("@") for tag in line.split())
    for tag in sorted(tags):
        config.addinivalue_line("markers", f"{tag}: feature file tag")

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    # when a UI test fails: save a PNG to reports/screenshots and embed it in report.html
    if report.when == "call" and report.failed:
        driver = getattr(item, "driver", None)
        if driver:
            save_screenshot(driver, item.name)
            extras = getattr(report, "extras", [])
            extras.append(pytest_html.extras.png(driver.get_screenshot_as_base64()))
            report.extras = extras

@pytest.fixture(scope="session")
def settings(pytestconfig):
    headless = pytestconfig.getoption("--headless")
    return load_settings(
        browser=pytestconfig.getoption("--browser"),
        headless=None if headless is None else headless == "true",
    )

@pytest.fixture(scope="session")
def base_url():
    server = start_server()
    yield f"http://{server.host}:{server.port}"
    server.stop()

@pytest.fixture
def driver(settings, base_url, request):
    driver = create_driver(settings)
    request.node.driver = driver      # lets the report hook find this browser
    yield driver
    driver.quit()
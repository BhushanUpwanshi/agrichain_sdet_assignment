import pytest
from config.settings import load_settings
from drivers.driver_factory import create_driver
from mock_site.server import start_server

def pytest_addoption(parser):
    parser.addoption("--browser", default=None, help="chrome or firefox(overrides settings.yaml)")
    parser.addoption("--headless", choices=["true","false"], default=None, help="true or false (overrides settings.yaml)")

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
def driver(settings, base_url):
    driver = create_driver(settings)
    yield driver
    driver.quit()
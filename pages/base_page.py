from selenium.webdriver.remote.webdriver import WebDriver
from utils.element_actions import ElementActions

class BasePage:
    PATH = ""

    def __init__(self, driver: WebDriver, base_url: str, timeout: int):
        self.driver = driver
        self.base_url = base_url
        self.actions = ElementActions(driver, timeout)

    def open(self):
        self.driver.get(f"{self.base_url}{self.PATH}")

    @property
    def title(self) -> str:
        return self.driver.title


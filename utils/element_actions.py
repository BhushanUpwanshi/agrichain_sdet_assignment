from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys

Locator = tuple[str, str]

class ElementActions:

    def __init__(self, driver: WebDriver, timeout: int):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def find(self, locator: Locator) -> WebElement:
        return self.wait.until(EC.visibility_of_element_located(locator),
            message=f"Element not visible: {locator}",)


    def click(self, locator: Locator):
        self.wait.until(EC.element_to_be_clickable(locator),
        message=f"Element not clickable:{locator}").click()
    
    def type(self, locator: Locator, text: str):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator: Locator) -> str:
        return self.find(locator).text
    
    def get_attribute(self, locator: Locator, name:str) -> str:
        return self.find(locator).get_attribute(name)

    def is_displayed(self, locator: Locator) -> bool:
        elements = self.driver.find_elements(*locator)
        return bool(elements) and elements[0].is_displayed()

    def wait_for_url(self, path: str) -> None:
        self.wait.until(EC.url_contains(path),
            message=f"URL did not contain '{path}'. Current URL: {self.driver.current_url}",)

    def is_visible(self, locator: Locator) -> bool:
        try:
            self.find(locator)
            return True
        except TimeoutException:
            return False

    def press_enter(self, locator: Locator) -> None:
        self.find(locator).send_keys(Keys.ENTER)
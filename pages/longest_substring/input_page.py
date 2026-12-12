from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.common.header import Header

class InputPage(BasePage):
    PATH = "/qa/input"

    STRING_INPUT = (By.XPATH, '//input[@name="input_string"]')
    SUBMIT_BUTTON = (By.CSS_SELECTOR, '[data-testid="submit-button"]')
    ERROR_MESSAGE = (By.CSS_SELECTOR, '[data-testid="error-message"]')

    def __init__(self, driver, base_url, timeout):
        super().__init__(driver, base_url, timeout)
        self.header = Header(driver, base_url, timeout)

    def get_placeholder(self) -> str:
        return self.actions.get_attribute(self.STRING_INPUT, "placeholder")

    def enter_text(self, text:str):
        self.actions.type(self.STRING_INPUT, text)

    def get_input_value(self) -> str:
        return self.actions.get_attribute(self.STRING_INPUT, "value")

    def click_submit(self):
        self.actions.click(self.SUBMIT_BUTTON)

    def get_error_message(self) -> str:
        return self.actions.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self) -> bool:
        return self.actions.is_displayed(self.ERROR_MESSAGE)

    def press_enter(self):
        self.actions.press_enter(self.STRING_INPUT)

    def get_input_label(self) -> str:
        return self.actions.get_attribute(self.STRING_INPUT, "aria-label")
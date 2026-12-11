from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.common.header import Header

class ResultPage(BasePage):
    PATH = "/qa/result"

    OUTPUT_VALUE = (By.XPATH, '//p[@data-testid="output-value"]')
    OUTPUT_LABEL = (By.XPATH, '//p[@data-testid="output-label"]')
    BACK_HOME_BUTTON = (By.XPATH, '//button[@data-testid="back-home-button"]')

    def __init__(self, driver, base_url, timeout):
        super().__init__(driver,base_url,timeout)
        self.header = Header(driver, base_url, timeout)

    def wait_until_loaded(self):
        self.actions.wait_for_url(self.PATH)
        self.actions.find(self.OUTPUT_VALUE)

    def get_output_label(self) -> str:
        return self.actions.get_text(self.OUTPUT_LABEL)

    def get_output(self) -> str:
        return self.actions.get_text(self.OUTPUT_VALUE)

    def click_back_to_home(self):
        self.actions.click(self.BACK_HOME_BUTTON)
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class Header(BasePage):
    LOGO = (By.XPATH, '//*[@data-testid="logo"]')
    TITLE = (By.CSS_SELECTOR, '[data-testid="site-title"]')
    LOGIN_LINK = (By.CSS_SELECTOR, '[data-testid="login-link"]')
    REGISTER_LINK = (By.CSS_SELECTOR, '[data-testid="register-link"]')
    
    def is_logo_visible(self) -> bool:
        return self.actions.is_visible(self.LOGO)

    def get_title(self) -> str:
        return self.actions.get_text(self.TITLE)
    
    def is_login_visible(self) -> bool:
        return self.actions.is_visible(self.LOGIN_LINK)

    def click_login(self):
        self.actions.click(self.LOGIN_LINK)

    def is_register_visible(self) -> bool:
        return self.actions.is_visible(self.REGISTER_LINK)

    def click_register(self):
        self.actions.click(self.REGISTER_LINK)
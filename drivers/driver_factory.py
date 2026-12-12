from selenium import webdriver
from config.settings import Settings

def create_driver(settings: Settings) -> webdriver.Remote:
    browser = settings.browser.lower()

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        if settings.headless:
            options.add_argument("--headless=new")
        driver = webdriver.Chrome(options=options)

    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        if settings.headless:
            options.add_argument("-headless")
        driver = webdriver.Firefox(options=options)
    
    elif browser == "edge":
        options = webdriver.EdgeOptions()
        if settings.headless:
            options.add_argument("--headless=new")
        driver = webdriver.Edge(options=options)

    else:
        raise ValueError(f"Unsupported browser '{settings.browser}'. Use chrome, firefox or edge.")
    
    driver.set_window_size(settings.window_width, settings.window_height)
    return driver
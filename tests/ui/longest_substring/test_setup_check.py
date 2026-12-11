from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time 

def test_input_page_opens(driver, base_url, settings):
    driver.get(f"{base_url}/qa/input")
    
    time.sleep(10)
    wait = WebDriverWait(driver, settings.explicit_wait) # waits for condition to meet, kinda like polling till it gets the expected output till mex time provided
    wait.until(EC.title_is("Agrichain - Longest Substring"))
    wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="string-input"]')))

    assert driver.title == "Agrichain - Longest Substring"
import pytest
from pytest_bdd import parsers, then, when
from pytest_check import check
from selenium.common.exceptions import NoAlertPresentException
from pages.common.header import Header
from utils.element_actions import ElementActions

@pytest.fixture
def header(driver, base_url, settings):
    return Header(driver, base_url, settings.explicit_wait)

@when("the user goes back in the browser")
def browser_back(driver):
    driver.back()

@when(parsers.parse("the user clicks the {link} link"))
def click_header_link(header, link):
    clicks = {"Login": header.click_login, "Register": header.click_register}
    clicks[link]()

@then(parsers.parse('the URL contains "{path}"'))
def url_contains(driver, settings, path):
    ElementActions(driver, settings.explicit_wait).wait_for_url(path)

@then("no browser alert is shown")
def no_alert(driver):
    with pytest.raises(NoAlertPresentException):
        driver.switch_to.alert

@then("the header shows the logo, title, Login and Register links")
def header_is_complete(header):
    with check:
        assert header.is_logo_visible(), "logo not visible"
    with check:
        assert header.get_title() == "Agrichain"
    with check:
        assert header.is_login_visible(), "Login link not visible"
    with check:
        assert header.is_register_visible(), "Register link not visible"
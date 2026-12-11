from pages.longest_substring.input_page import InputPage
from pages.longest_substring.result_page import ResultPage
from pytest_check import check

def test_submit_shows_result(driver, base_url, settings):
    input_page = InputPage(driver, base_url, settings.explicit_wait)
    input_page.open()
    input_page.enter_text("abcabcbb")
    input_page.click_submit()

    result_page = ResultPage(driver, base_url, settings.explicit_wait)
    result_page.wait_until_loaded()
    assert result_page.get_output() == "3"

def test_e2e_regression(driver, base_url, settings):
    input_page = InputPage(driver, base_url, settings.explicit_wait)
    input_page.open()
    with check:
        assert input_page.header.is_logo_visible()
    with check:
        assert input_page.header.get_title() == "Agrichain"
    with check:
        assert input_page.header.is_login_visible()
    with check:
        assert input_page.header.is_register_visible()
    
    with check:
        assert input_page.get_placeholder() == "Enter String Input..."
    input_page.enter_text("bbbbb")
    with check:
        assert input_page.get_input_value() == "bbbbb"
    input_page.click_submit()
    
    result_page = ResultPage(driver, base_url, settings.explicit_wait)
    result_page.wait_until_loaded()
    
    assert result_page.get_output() == "1"
    
    result_page.click_back_to_home()
    input_page.actions.wait_for_url(InputPage.PATH)
    assert input_page.get_input_value() == ""


def test_empty_input_shows_error(driver, base_url, settings):
    input_page = InputPage(driver, base_url, settings.explicit_wait)
    input_page.open()
    input_page.click_submit()
    assert input_page.get_error_message() == "Please enter a string."
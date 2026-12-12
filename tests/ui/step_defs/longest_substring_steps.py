import pytest
from pytest_bdd import given, when, then, parsers
from pages.longest_substring.input_page import InputPage
from pages.longest_substring.result_page import ResultPage

@pytest.fixture
def input_page(driver, base_url, settings):
    return InputPage(driver, base_url, settings.explicit_wait)

@pytest.fixture
def result_page(driver, base_url, settings):
    return ResultPage(driver, base_url, settings.explicit_wait)

#Given
@given("the user is on the input page")
def open_input_page(input_page):
    input_page.open()

#When
@when("the user clicks Submit")
def click_submit(input_page):
    input_page.click_submit()

@when(parsers.re(r'the user submits "(?P<text>.*)"'))
def submit_text(input_page, text):
    input_page.enter_text(text)
    input_page.click_submit()

@when(parsers.parse("the user submits a string of {count:d} characters"))
def submit_long_string(input_page, count):
    input_page.enter_text("x" * count)
    input_page.click_submit()

@when("the user clicks Back to Home")
def click_back_to_home(result_page):
    result_page.click_back_to_home()

@when("the user opens the result page directly")
def open_result_page(result_page):
    result_page.open()

@when(parsers.re(r'the user enters "(?P<text>.*)"'))
def enter_text(input_page, text):
    input_page.enter_text(text)


@when("the user presses Enter")
def press_enter(input_page):
    input_page.press_enter()


@when(parsers.re(r'the user submits a string of (?P<count>\d+) characters starting with "(?P<start>.*)"'))
def submit_long_string_starting_with(input_page, count, start):
    text = start + "x" * (int(count) - len(start))
    input_page.enter_text(text)
    input_page.click_submit()

#then
@then(parsers.re(r'the result page shows "(?P<expected>.*)"'))
def result_shows(result_page, expected):
    result_page.wait_until_loaded()
    assert result_page.get_output() == expected

@then(parsers.re(r'the error "(?P<message>.*)" is shown'))
def error_is_shown(input_page, message):
    assert input_page.get_error_message() == message

@then("the input box is empty")
def input_is_empty(input_page):
    assert input_page.get_input_value() == ""

@then(parsers.parse('the input placeholder reads "{text}"'))
def placeholder_reads(input_page, text):
    assert input_page.get_placeholder() == text

@then(parsers.re(r'the input box holds a string of (?P<count>\d+) characters starting with "(?P<start>.*)"'))
def input_holds_long_string(input_page, count, start):
    value = input_page.get_input_value()
    assert len(value) == int(count)
    assert value.startswith(start)


@then(parsers.parse('the input box has the label "{label}"'))
def input_has_label(input_page, label):
    assert input_page.get_input_label() == label
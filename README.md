# Agrichain SDET Assignment

Hi team, please find the details of the assignment as below.

- Problem 1: length of the longest substring without repeating characters, in Python.
- Problem 2: test cases for a site that does the same thing in a browser, plus a Selenium + pytest-bdd framework that automates them.

As the assignment asked to automate the dummy url-endpoints I have created one small mock server on which the tests are running, to achieve end to end testing of real logic.

Live test report: https://bhushanupwanshi.github.io/agrichain_sdet_assignment/

## Problem 1

Code: [src/longest_substring/longest_substring.py](src/longest_substring/longest_substring.py)

There are two approaches. The main one is a sliding window that remembers where each character was last seen, which runs in O(n). The second one checks every starting point with a set, which is O(n²) but easy to check by hand, so the unit tests use it to cross-check the first one on random strings.

to run the problem one program: python -m src.longest_substring.main
___
## Problem 2

Test cases

All test cases are in [test_cases/longest_substring.csv](test_cases/longest_substring.csv): 39 cases, 24 automated and 15 manual. Every manual case says why it's manual.

Each automated case has a tag with the same ID in a feature file, so one case can be run by its ID: pytest -m TC_LS_008

Two things I'd raise with the team rather than test as-is:

- TC_LS_024: after an empty submit, the error shows on the home page but the URL is /qa/result. The brief doesn't say what should happen.
- TC_LS_005: input with only spaces is accepted and returns 1. That may or may not be what the product wants.


Framework layout

```
.
├── src/longest_substring/
├── mock_site/
│   ├── server.py
│   └── longest_substring/
├── config/
│   ├── settings.yaml
│   └── settings.py
├── drivers/driver_factory.py
├── utils/
│   ├── element_actions.py
│   └── screenshots.py
├── pages/
│   ├── base_page.py
│   ├── common/header.py
│   └── longest_substring/
├── features/longest_substring/
├── data/longest_substring/
├── tests/
│   ├── unit/
│   └── ui/
│       ├── step_defs/
│       └── test_longest_substring_ui.py
├── test_cases/
├── conftest.py
└── .github/workflows/ci_run.yml
```

The browser is set up in drivers/driver_factory.py and handed to tests by the driver fixture in conftest.py. Web elements live in the page objects under pages/. Test scenarios are written in Gherkin under features/, and the steps that run them are in tests/ui/step_defs/. Test data sits in the Examples tables of the feature files, and in data/ for the unit tests.

To add another problem, add a folder with the same name under src/, mock_site/, pages/, features/ and data/, a steps file under tests/ui/step_defs/, and a line in pytest_plugins in conftest.py. Nothing shared has to change.

___
Running the tests

Needs Python 3.12 and Chrome. Selenium downloads the driver by itself.


python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

pytest
pytest tests/unit
pytest tests/ui --headless=false
pytest tests/ui --browser=firefox
pytest -m smoke
pytest -m TC_LS_013
pytest -m "not demo_failure"

___
The mock site starts by itself on a free port for each test run. To click through it by hand, run the command below and open http://127.0.0.1:8000/qa/input.

To start the mock server: python -m mock_site.server

___
## Failure demo

features/longest_substring/demo_failure.feature fails on purpose. It expects 4 for abcabcbb, where the right answer is 3. It's there to show what happens on a failure: the screenshot is saved to reports/screenshots/ and attached to the Allure report. Because of it, a full run and the UI jobs in CI always show one failure.

___
## Reports

Every run writes its results to reports/.

Allure is the main report. CI publishes it to the link at the top, one report per browser. To open it locally you need the Allure CLI and Java, then run allure serve reports/allure-results.

![Allure overview](docs/images/allure-overview.png)

When a test fails, a screenshot of the browser at that moment gets attached to it. The demo failure shows this: the test expected 4, the page shows 3.

![Failed test with screenshot](docs/images/allure-failure.png)

CTRF writes reports/ctrf-report.json, which CI reads to show a pass/fail table on the run page.

## CI

[ci_run.yml](.github/workflows/ci_run.yml) runs on every push and pull request, and can be started by hand from the Actions tab. Unit tests run first. If they pass, the UI tests run in Chrome, Firefox and Edge in parallel, and each browser job uploads its reports. On main, the Allure reports are published to GitHub Pages.

![CI run](docs/images/ci-summary.png)

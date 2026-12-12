@longest_substring
Feature: Screenshot on failure demo

    @demo_failure
    Scenario: Wrong expected value fails and saves a screenshot
        Given the user is on the input page
        When the user submits "abcabcbb"
        Then the result page shows "4"
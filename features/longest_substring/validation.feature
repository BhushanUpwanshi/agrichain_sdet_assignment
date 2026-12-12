@longest_substring
Feature: Input validation

    Background:
        Given the user is on the input page

    @negative @smoke @TC_LS_008
    Scenario: Submitting an empty input shows an error
        When the user clicks Submit
        Then the error "Please enter a string." is shown

    @negative @TC_LS_009
    Scenario: Input over 1000 characters shows an error
        When the user submits a string of 1001 characters
        Then the error "Input must be 1,000 characters or fewer." is shown

    @boundary @TC_LS_010
    Scenario: Input of exactly 1000 characters is accepted
        When the user submits a string of 1000 characters
        Then the result page shows "1"

    @TC_LS_011
    Scenario: User can submit again after an error
        When the user clicks Submit
        Then the error "Please enter a string." is shown
        When the user submits "abc"
        Then the result page shows "3"

    @TC_LS_012
    Scenario: Entered text stays in the box when the length error is shown
        When the user submits a string of 1001 characters starting with "abc"
        Then the error "Input must be 1,000 characters or fewer." is shown
        And the input box holds a string of 1001 characters starting with "abc"

    @TC_LS_013
    Scenario: Pressing Enter submits the form
        When the user enters "abc"
        And the user presses Enter
        Then the result page shows "3"
@longest_substring
Feature: Input validation

    Background:
        Given the user is on the input page

    @negative @smoke @TC_LS_010
    Scenario: Submitting an empty input shows an error
        When the user clicks Submit
        Then the error "Please enter a string." is shown

    @negative @TC_LS_011
    Scenario: Input over 1000 character shows an error
        When the user submits a string of 1001 characters
        Then the error "Input must be 1,000 characters or fewer." is shown

    @boundary @TC_LS_012
    Scenario: Input of exactly 1000 character is accepted
        When the user submits a string of 1000 characters
        Then the result page shows "1"

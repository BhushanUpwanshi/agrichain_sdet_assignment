@longest_substring
Feature: Navigation and layout

    Background:
        Given the user is on the input page

    @smoke @TC_LS_020
    Scenario: Header is shown on the input page
        Then the header shows the logo, title, Login and Register links
        
    @TC_LS_021
    Scenario: Header is shown on the result page
        When the user submits "abc"
        Then the result page shows "3"
        And the header shows the logo, title, Login and Register links

    @TC_LS_022
    Scenario: Input box shows its placeholder
        Then the input placeholder reads "Enter String Input..."

    @TC_LS_023
    Scenario: Back to Home returns to an empty input page
        When the user submits "abc"
        And the user clicks Back to Home
        Then the URL contains "/qa/input"
        And the input box is empty

    @TC_LS_024
    Scenario: Browser back from the result page returns to the input page
        When the user submits "abc"
        Then the result page shows "3"
        When the user goes back in the browser
        Then the URL contains "/qa/input"

    @TC_LS_025
    Scenario: Opening the result page directly redirects to the input page
        When the user opens the result page directly
        Then the URL contains "/qa/input"

    @TC_LS_026
    Scenario Outline: Header links open their pages
        When the user clicks the <link> link
        Then the URL contains "<path>"

        Examples:
        | link     | path      |
        | Login    | /login    |
        | Register | /register |
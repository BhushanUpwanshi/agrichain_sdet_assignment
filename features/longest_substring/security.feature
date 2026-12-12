@longest_substring
Feature: Script and special-character input

    Background:
        Given the user is on the input page

    @security @TC_LS_025
    Scenario Outline: Script, HTML and SQL-like input is treated as plain text
        When the user submits "<payload>"
        Then the result page shows "<length>"
        And no browser alert is shown

        Examples:
        | payload                   | length |
        | <script>alert(1)</script> | 13     |
        | <b>bold</b>               | 7      |
        | ' OR '1'='1               | 5      |

    @security @TC_LS_026
    Scenario: Script shown back in the input box after an error does not run
        When the user submits a string of 1001 characters starting with "<script>alert(1)</script>"
        Then the error "Input must be 1,000 characters or fewer." is shown
        And the input box holds a string of 1001 characters starting with "<script>alert(1)</script>"
        And no browser alert is shown
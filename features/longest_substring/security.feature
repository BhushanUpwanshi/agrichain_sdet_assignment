@longest_substring
Feature: Script and special-character input

    Background:
        Given the user is on the input page

    @security @TC_LS_030
    Scenario Outline: Script, HTML and SQL-like input is treated as plain text
        When the user submits "<payload>"
        Then the result page shows "<length>"
        And no browser alert is shown

        Examples:
        | payload                   | length |
        | <script>alert(1)</script> | 13     |
        | <b>bold</b>               | 7      |
        | ' OR '1'='1               | 5      |
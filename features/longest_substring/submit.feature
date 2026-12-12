@longest_substring
Feature: Longest substring result
    A user enters a string and sees the length of its longest substring without repeating characters.

    Background:
        Given the user is on the input page

    @smoke @TC_LS_001
    Scenario Outline: Examples from the brief show the correct length
        When the user submits "<text>"
        Then the result page shows "<length>"

        Examples:
            | text     | length |
            | abcabcbb | 3      |
            | bbbbb    | 1      |
            | pwwkew   | 3      |

    @regression @TC_LS_002
    Scenario Outline: Edge case inputs show the correct length
        When the user submits "<text>"
        Then the result page shows "<length>"

        Examples:
            | text                       | length |
            | a                          | 1      |
            | abba                       | 2      |
            | dvdf                       | 3      |
            | aA                         | 2      |
            | 12!@12                     | 4      |
            | a b c a                    | 3      |
            | éàéà                       | 2      |
            | abcdefghijklmnopqrstuvwxyz | 26     |


    @regression @TC_LS_003
    Scenario: A single space counts as one character
        When the user submits " "
        Then the result page shows "1"

    
    @regression @TC_LS_004
    Scenario: Spaces at the start and end are counted
        When the user submits " ab "
        Then the result page shows "3"

    
    @regression @TC_LS_005
    Scenario: Input with only spaces
        When the user submits "   "
        Then the result page shows "1"
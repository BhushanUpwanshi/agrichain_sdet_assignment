from src.longest_substring.longest_substring import LongestSubstring

if __name__ == "__main__":
    longest_sub = LongestSubstring()
    inputs = [ "abcaabcabcbb", "bbbbb", "pwwkew", "", " ", "au", "dvdf", "anviaj"]

    for input in inputs:
        print(f"The length of the longest substring without repeating characters in '{input}' is: {longest_sub.length_of_longest_substring(input)}")
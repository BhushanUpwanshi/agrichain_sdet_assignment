class LongestSubstring:

    """
    Problem 1:
    Program for following:
    Given a string, find the length of the longest substring without repeating characters. For example, the longest substring without repeating letters for "abcabcbb" is "abc", for which the length is 3. For "bbbbb" the longest substring is "b", with the length of 1
    -->
        approach 1: Brute Force - double loop
        - used 2 pointers i and j in two loops to traverse entire string considering each substring to check for unique characters using set.
        - Time complexity: O(n^2)
        - Space complexity: O(n)
    """
    def length_of_longest_substring_double_looping(self, string: str) -> int:
        max_len = 0
        for i in range(len(string)):
            char_set = set()
            current_len = 0
            for j in range(i, len(string)):
                if string[j] in char_set:
                    break
                char_set.add(string[j])
                current_len += 1
            max_len = max(max_len, current_len)
        return max_len

    """
    approach 2: sliding window
    - used 2 pointers left and right as window anchors to traverse entire string in single loop and dictionary to store char and its index
    - Time complexity: O(n)
    - Space complexity: O(n)
    """
    def length_of_longest_substring(self, string: str) -> int:
        char_dict = {}
        left_idx =0
        max_len = 0

        for right_idx in range(len(string)):
            right_char = string[right_idx]
            
            if right_char in char_dict and char_dict[right_char] >= left_idx:
                left_idx = char_dict[right_char] + 1
            
            char_dict[right_char] = right_idx

            max_len = max(max_len, right_idx - left_idx + 1)
        return max_len
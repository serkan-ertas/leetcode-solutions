class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_length = 0
        window = 0
        letter_set = set()
        for idx, letter in enumerate(s):
            if letter in letter_set:
                while s[idx-window] != letter:
                    letter_set.remove(s[idx-window])
                    window -= 1
            else:
                letter_set.add(letter)
                window += 1
                max_length = max(max_length, window)
        return max_length

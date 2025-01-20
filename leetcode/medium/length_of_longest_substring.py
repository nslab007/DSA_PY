class Solution:
    """
    
    Top scorer on leetcode

    Sliding window problem with Two pointers problem and hashset datastrucutre

    
    """
    def lengthOfLongestSubstring(self, s: str) -> int:
        hashmap = {}
        length = 0
        start = 0
        for i in range(0, len(s)):
            if s[i] in hashmap:
                current_char_idx = hashmap[s[i]] # the index of the last occurence of the character
                start = max(start, current_char_idx + 1) # take the greatest value for start

            hashmap[s[i]] = i # update the last occurence index of the character
            length = max(length, i - start + 1)

        return length



        





so = Solution()

s = "abcabcbb" 
# Output: 3
# Explanation: The answer is "abc", with the length of 3.
print("Longest substring without repetition of \"", s, "\" = ", so.lengthOfLongestSubstring(s))


s = "bbbbb"
# Output: 1
# Explanation: The answer is "b", with the length of 1.
print("Longest substring without repetition of \"", s, "\" = ", so.lengthOfLongestSubstring(s))


s = "pwwkew"
# Output: 3
# Explanation: The answer is "wke", with the length of 3.
# Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.
print("Longest substring without repetition of \"", s, "\" = ", so.lengthOfLongestSubstring(s))

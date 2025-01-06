class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        counter = 0
        """ -1 is the last value as python for loop is not using this last value """
        for i in range(len(s) - 1, -1, -1):
            if s[i] == " ":
                if counter > 0:
                    return counter
                continue
            else:
                counter += 1        

        return counter
    


solution = Solution()
s = "Hello World"
# Output: 5
print("length of the last word of \"", s, "\" is equal to ", solution.lengthOfLastWord(s))

s = "   fly me   to   the moon  "
# Output: 4
print("length of the last word of \"", s, "\" is equal to ", solution.lengthOfLastWord(s))


s = "luffy is still joyboy"
# Output: 6
print("length of the last word of \"", s, "\" is equal to ", solution.lengthOfLastWord(s))

s = "aaa bb c"
# Output: 6
print("length of the last word of \"", s, "\" is equal to ", solution.lengthOfLastWord(s))

s = "aaa bb c       "
# Output: 6
print("length of the last word of \"", s, "\" is equal to ", solution.lengthOfLastWord(s))

s = "ac"
# Output: 6
print("length of the last word of \"", s, "\" is equal to ", solution.lengthOfLastWord(s))

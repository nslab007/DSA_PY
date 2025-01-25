class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        value = 0
        exponent = 0
        for i in range(len(columnTitle) - 1, -1, -1): # -1 as end here as Python is not taking the last
            position_value = (ord(columnTitle[i])) # ord(x) will get the ascii code of a character
            value += (position_value - 64) * 26 ** exponent
            exponent += 1
        
        return value



        



s = Solution()


columnTitle = "A"
# Output: 1
print(columnTitle, " as number = ", s.titleToNumber(columnTitle=columnTitle))



columnTitle = "AB"
# Output: 28
print(columnTitle, " as number = ", s.titleToNumber(columnTitle=columnTitle))



columnTitle = "ZY"
# Output: 701
print(columnTitle, " as number = ", s.titleToNumber(columnTitle=columnTitle))



class Solution:
    """
    This is a top scorer on leetcode
    """
    def convertToTitle(self, columnNumber: int) -> str:
        # its better to use stack or queue and loop it at the end 
        output = "" 
        while columnNumber > 0:
            r = columnNumber % 26
            columnNumber = columnNumber // 26

            if r == 0:
                output = 'Z' + output
                columnNumber -= 1
            else:
                """
                ord(A) = 65, but as we are shifted from 0 to 1 (A=1 in our exercice), we need to shift it back 
                to 65 - 1 = 64
                """
                output = chr(64 + r) + output

        return str(output)









s = Solution()

columnNumber = 1
# Output: "A"
print(columnNumber, " as excel title = ", s.convertToTitle(columnNumber=columnNumber))



columnNumber = 28
# Output: "AB"
print(columnNumber, " as excel title = ", s.convertToTitle(columnNumber=columnNumber))



columnNumber = 701
# Output: "ZY"
print(columnNumber, " as excel title = ", s.convertToTitle(columnNumber=columnNumber))


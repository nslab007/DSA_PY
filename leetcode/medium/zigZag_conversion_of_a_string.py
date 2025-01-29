class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if len(s) <= 1:
            return s
        if numRows == 1:
            return s
        if numRows > len(s):
            return s

        m1 = numRows - 1
        
        visits =  [False for _ in range(len(s))]
        output = ""
        """
        i here means row of the output
        """
        for i in range(0, numRows): #python wont take the last value of range
            alpha = 0
            sign = -1
            v = (m1 * 2 * alpha) + (2 * m1) + (i * sign) 

            output+=s[i]          
            # local = s[i]
            visits[i] = True
            while v < len(s):
                if visits[v] == False:
                    # local += s[v]
                    output += s[v]
                    visits[v] = True
                sign *= -1
                if sign < 0:
                    alpha += 1
                v = (m1 * 2 * alpha) + (2 * m1) + (i * sign)
                
            # output +=  local
            
        return output


    """
    This is the top scorer on leetcode
    """
    def convert_leetcode_topscorer(self, s: str, numRows: int) -> str:
        if numRows == 1 or numRows >= len(s):
            return s

        # Create a list of strings for each row
        rows = [""] * numRows
        current_row = 0
        going_down = False

        # Iterate over each character in the string
        for char in s:
            rows[current_row] += char
            # Change direction at the top or bottom row
            if current_row == 0 or current_row == numRows - 1:
                going_down = not going_down
            # Move to the next row
            current_row += 1 if going_down else -1

        # Combine all rows into the final string
        return "".join(rows)


so = Solution()

s = "PAYPALISHIRING"
numRows = 3
# Output: "PAHNAPLSIIGYIR"
print(s, " as zigzag of ", numRows, " is  = ", so.convert(s, numRows))



s = "PAYPALISHIRING"
numRows = 4
print(s, " as zigzag of ", numRows, " is  = ", so.convert(s, numRows))
# Output: "PINALSIGYAHRPI"
# Explanation:
# P     I    N
# A   L S  I G
# Y A   H R
# P     I

s = "A"
numRows = 1
# Output: "A"
print(s, " as zigzag of ", numRows, " is  = ", so.convert(s, numRows))



s = "AB"
numRows = 1
print(s, " as zigzag of ", numRows, " is  = ", so.convert(s, numRows))




s = "AB"
numRows = 3
print(s, " as zigzag of ", numRows, " is  = ", so.convert(s, numRows))
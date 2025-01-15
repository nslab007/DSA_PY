from typing import List


class Solution:
    """
    This is a leetcode top scorer

    The idea here is to store each line result per iteration, and overwrite it with the next line after computation

    As the first and last values are always = 1, we don't need to compute them
    """
    def getRow(self, rowIndex: int) -> List[int]:
        if rowIndex < 0:
            return []       

        if rowIndex == 0:
            return [1]
        if rowIndex == 1:
            return [1, 1]
        
        temp = [1, 1]
        for i in range(2, rowIndex + 1):
            current_temp = []
            for j in range(1, i):
                current_temp.append(temp[j] + temp[j - 1])
            temp = [1] + current_temp + [1]
        
        return temp









s = Solution()



rowIndex = 3
# Output: [1,3,3,1]
print("for row index ", rowIndex, " we have :", s.getRow(rowIndex=rowIndex))

rowIndex = 0
# Output: [1]
print("for row index ", rowIndex, " we have :", s.getRow(rowIndex=rowIndex))


rowIndex = 1
# Output: [1,1]
print("for row index ", rowIndex, " we have :", s.getRow(rowIndex=rowIndex))

rowIndex = -1
# Output: []
print("for row index ", rowIndex, " we have :", s.getRow(rowIndex=rowIndex))


rowIndex = 1000
# Output: []
print("for row index ", rowIndex, " we have :", s.getRow(rowIndex=rowIndex))
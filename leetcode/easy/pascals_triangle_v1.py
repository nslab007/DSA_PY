import math
from typing import List



class Solution:
    """

    Time complexity top scorer 
    
    
    """
    def generate(self, numRows: int) -> List[List[int]]:
        if numRows == 0: 
            return []
        if numRows == 1:
            return [[1]]
        
        output = [[1]]
        for i in range(1, numRows):
            local = [1]
            for j in range(1, i):
                k = output[i - 1][j - 1] + output[i - 1][j]
                local.append(k)
            local.append(1)
            output.append(local)
        
        return output
            


    def generate_v2(self, numRows: int) -> List[List[int]]:
        if numRows == 0: 
            return []
        if numRows == 1:
            return [[1]]
        
        output = [[1]]
        for i in range(1, numRows):
            output.append([1])
            for j in range(1, i):
                output[i].append(output[i - 1][j - 1] + output[i - 1][j])
            output[i].append(1)
        return output



    """
    This code is a Space complexity top scorer
    """
    def generate_memory_top_scorer_leetcode(self, numRows: int) -> List[List[int]]:
        retval = []
        for i in range(numRows):
            row = []
            for j in range(i + 1):
                row.append(math.comb(i, j))
            retval.append(row)
        return retval






s = Solution()



numRows = 5
# Output: [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]
print("Pascal's triangle for ", numRows, " is ", s.generate(numRows=numRows))
print("Pascal's triangle for V2", numRows, " is ", s.generate_v2(numRows=numRows))





numRows = 1
# Output: [[1]]
print("Pascal's triangle for ", numRows, " is ", s.generate(numRows=numRows))
print("Pascal's triangle for V2", numRows, " is ", s.generate_v2(numRows=numRows))

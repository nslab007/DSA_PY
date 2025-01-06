from typing import List


class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        for i in range(len(digits) - 1, -1, -1):            

            if digits[i] != 9:
                digits[i] += 1
                return digits
            
            digits[i] = 0

        if digits[0] == 0:
            digits.insert(0, 1)

        return digits


        
        




s = Solution()

digits = [1,2,3]
# Output: [1,2,4]
print(" + 1 = ", s.plusOne(digits=digits))


digits = [4,3,2,1]
# Output: [4,3,2,2]
print( " + 1 = ", s.plusOne(digits=digits))


digits = [9]
# Output: [1,0]
print(  " + 1 = ", s.plusOne(digits=digits))


digits = [9, 9, 9]
# Output: [1,0]
print(  " + 1 = ", s.plusOne(digits=digits))


digits = [9, 9, 0]
# Output: [1,0]
print(  " + 1 = ", s.plusOne(digits=digits))
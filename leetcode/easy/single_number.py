from typing import List


class Solution:
    """
    This kind of problem requires usage of XOR operation.

    As reminder, XOR(a, b) = 1 only if a != b

    a, b | result
    -----|-------
    0, 0 | 0
    0, 1 | 1
    1, 0 | 1
    1, 1 | 0
    
    """
    def singleNumber(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        out = nums[0]
        for i in range(1, len(nums)):
            out = out ^ nums[i]
        
        return out





s = Solution()

nums = [2,2,1]
# Output: 1
print("The duplicate number from ", nums, " is ", s.singleNumber(nums=nums))

nums = [4,1,2,1,2]
# Output: 4
print("The duplicate number from ", nums, " is ", s.singleNumber(nums=nums))


nums = [1]
# Output: 1
print("The duplicate number from ", nums, " is ", s.singleNumber(nums=nums))




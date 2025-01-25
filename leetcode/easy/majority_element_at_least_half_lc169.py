from typing import List


class Solution:
    """
    Boyer-Moore algorithm -> only works
         if the majority has more than half occupation of the input array
    """
    def majorityElement(self, nums: List[int]) -> int:
        majority = -1
        count = 0
        for n in nums:
            if count == 0:
                majority = n
            if n == majority:
                count += 1
            else:
                count -= 1
        
        return majority




s = Solution()

nums = [3,2,3]
# Output: 3
print("majority = ", s.majorityElement(nums=nums))

nums = [2,2,1,1,1,2,2]
# Output: 2
print("majority = ", s.majorityElement(nums=nums))




        
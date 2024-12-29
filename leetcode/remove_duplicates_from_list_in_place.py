from typing import List


class Solution:
    """ This is a top leetcode answer 
    


    Throw non duplicates in the left of the Array

    We do not even need to care about the duplicates ones so we just throw them away, 
        or replace them with underscore
    
    """
    def removeDuplicates(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0

        """ Use two pointers """
        ptr_slow = 0
        ptr_fast = 1

        while ptr_fast < len(nums):
            if nums[ptr_slow] == nums[ptr_fast]:
                ptr_fast += 1
            else:
                ptr_slow += 1
                nums[ptr_slow] = nums[ptr_fast]
                ptr_fast += 1
        
        return ptr_slow + 1





s = Solution()

nums = [1,1,2]
# Output: 2, nums = [1,2,_]
output = s.removeDuplicates(nums=nums)
print("filtered count =", output, ", array =", nums)


nums = [0,0,1,1,1,2,2,3,3,4]
#Output: 5, nums = [0,1,2,3,4,_,_,_,_,_]
output = s.removeDuplicates(nums=nums)
print("filtered count =", output, ", array =", nums)


nums = [0]
#Output: 1, nums = [0]
output = s.removeDuplicates(nums=nums)
print("filtered count =", output, ", array =", nums)


nums = []
#Output: 0, nums = []
output = s.removeDuplicates(nums=nums)
print("filtered count =", output, ", array =", nums)


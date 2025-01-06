from typing import List



"""
This is a top tier execution time solution O(logN)

but may be better by using just a while loop instead of the recursion



"""

class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        return self.binary_search_or_insert(nums, 0, len(nums) -1, target)
    

    def binary_search_or_insert(self, nums: List[int], min:int, max: int, target: int):
        if len(nums) == 0:
            return 0
        if max < min:
            return max + 1 # after the end of the array
        if target > nums[max]:
            return max + 1
        

        segment_length = max - min + 1
        mid = segment_length // 2
        mid_position = min + mid
        if target == nums[mid_position]:
            return mid_position
        if segment_length == 1: # if there's only one element left in the array, eg: [2]
            if target < nums[mid_position]:
                return # if target is smaller than current minimum, so the insertion should be at the current min position
            else:
                return min + 1 # if target is greater than current minimum, so the insertion should be just after the min position
        elif target < nums[mid_position]:
            return self.binary_search_or_insert(nums, min, mid_position - 1, target)
        else:
            return self.binary_search_or_insert(nums, mid_position + 1, len(nums) -1, target)




s = Solution()


nums = [2,7,8,9,10]
target = 9
# Output: 3
output = s.searchInsert(nums=nums, target=target)
print(nums, " target=", target, " -> ", output)


nums = [1,2,4,6,7]
target = 3
# Output: 2
output = s.searchInsert(nums=nums, target=target)
print(nums, " target=", target, " -> ", output)

nums = [1,3,5]
target = 5
# Output: 2
output = s.searchInsert(nums=nums, target=target)
print(nums, " target=", target, " -> ", output)


nums = [1,3,5]
target = 4
# Output: 2
output = s.searchInsert(nums=nums, target=target)
print(nums, " target=", target, " -> ", output)



nums = [1,3]
target = 4
# Output: 2
output = s.searchInsert(nums=nums, target=target)
print(nums, " target=", target, " -> ", output)


nums = [1,3,5,6]
target = 5
# Output: 2
output = s.searchInsert(nums=nums, target=target)
print(nums, " target=", target, " -> ", output)


nums = [1,3,5,6]
target = 2
# Output: 1
output = s.searchInsert(nums=nums, target=target)
print(nums, " target=", target, " -> ", output)



nums = [1,3,5,6]
target = 7
# Output: 4
output = s.searchInsert(nums=nums, target=target)
print(nums, " target=", target, " -> ", output)



nums = [1]
target = 1
output = s.searchInsert(nums=nums, target=target)
print(nums, " target=", target, " -> ", output)


nums = [1]
target = 0
output = s.searchInsert(nums=nums, target=target)
print(nums, " target=", target, " -> ", output)


nums = [1]
target = 2
output = s.searchInsert(nums=nums, target=target)
print(nums, " target=", target, " -> ", output)


nums = []
target = 2
output = s.searchInsert(nums=nums, target=target)
print(nums, " target=", target, " -> ", output)
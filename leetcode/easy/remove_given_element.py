class Solution(object):


    """ This is a top scorer on leetcode :)
     
    The same strategy as "removeDuplicates" as it is an in place algorithm
    
    We use two pointers, 
    - one to determine the last not equal to target value
    - and another one in order to traverse the array

        """
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        

        ptr_slow = -1
        ptr_fast = 0

        while ptr_fast < len(nums):
            if nums[ptr_fast] == val:
                ptr_fast += 1
            else:
                ptr_slow += 1
                nums[ptr_slow] = nums[ptr_fast]
                ptr_fast += 1      

        return ptr_slow + 1





s = Solution()
nums = [3,2,2,3]
val = 3
# Output: 2, nums = [2,2,_,_]
output = s.removeElement(nums=nums, val=val)
print("after removing :", val, " we got array =", nums, " and diff count= ", output)


nums = [0,1,2,2,3,0,4,2]
val = 2
# Output: 5, nums = [0,1,4,0,3,_,_,_]
output = s.removeElement(nums=nums, val=val)
print("after removing :", val, " we got array =", nums, " and diff count= ", output)


nums = []
val = 10
output = s.removeElement(nums=nums, val=val)
print("after removing :", val, " we got array =", nums, " and diff count= ", output)


nums = [1]
val = 2
output = s.removeElement(nums=nums, val=val)
print("after removing :", val, " we got array =", nums, " and diff count= ", output)

nums = [1]
val = 1
output = s.removeElement(nums=nums, val=val)
print("after removing :", val, " we got array =", nums, " and diff count= ", output)


nums = [1, 1, 2, 3]
val = 1
output = s.removeElement(nums=nums, val=val)
print("after removing :", val, " we got array =", nums, " and diff count= ", output)

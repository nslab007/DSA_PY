from typing import List


class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """

        pos_num1 = m - 1
        pos_num2 = n - 1

        n_plus_m = m + n
        insert_position = n_plus_m - 1

        # loop until theres one of the pointers that is outside of the leftmost boundary, it means -1
        # the purpose is to take [0] too

        while pos_num1 > -1 and pos_num2 > -1: # could be rewritten as >= 0 but -1 is more readable
            if nums1[pos_num1] >= nums2[pos_num2]:
                nums1[insert_position] = nums1[pos_num1]
                pos_num1 -= 1
            else:
                nums1[insert_position] = nums2[pos_num2]
                pos_num2 -= 1
            insert_position -= 1



        """
        
        range(pos, -1 => -1 as python is not visiting the last item at -1)
        
        """
        if pos_num1 > -1:
            for i in range(pos_num1, -1, -1):
                nums1[insert_position] = nums1[i]
                insert_position -= 1
        else:
            
            for i in range(pos_num2, -1, -1):
                nums1[insert_position] = nums2[i]
                insert_position -= 1










s = Solution()

# Example 1:

nums1 = [1,2,3,0,0,0]
m = 3
nums2 = [2,5,6]
n = 3
# Output: [1,2,2,3,5,6]
# Explanation: The arrays we are merging are [1,2,3] and [2,5,6].
# The result of the merge is [1,2,2,3,5,6] with the underlined elements coming from nums1.
s.merge(nums1=nums1, m=m, nums2=nums2, n=n)
print("sorted = ", nums1)



# Example 2:
nums1 = [1]
m = 1
nums2 = []
n = 0
# Output: [1]
# Explanation: The arrays we are merging are [1] and [].
# The result of the merge is [1].
s.merge(nums1=nums1, m=m, nums2=nums2, n=n)
print("sorted = ", nums1)


# Example 3:
nums1 = [0]
m = 0
nums2 = [1]
n = 1
# Output: [1]
# Explanation: The arrays we are merging are [] and [1].
# The result of the merge is [1].
# Note that because m = 0, there are no elements in nums1. The 0 is only there to ensure the merge result can fit in nums1.
s.merge(nums1=nums1, m=m, nums2=nums2, n=n)
print("sorted = ", nums1)



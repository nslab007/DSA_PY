class Solution(object):

    """ Not efficient """
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        # put in hash table
        hash_table = {}
        for i in range(0, len(nums)):
            hash_table[nums[i]] = i

        
        for i in range(0, len(nums)):
            rest = target - nums[i]
            idx_2 = hash_table.get(rest, -1) 
            if i != idx_2 and idx_2 > -1:
                print (nums, " found: ", [i, idx_2])
                return




    """ This solution is faster"""
    def twoSum2(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        # put in hash table
        hash_table = {}
        for i in range(0, len(nums)):
            rest = target - nums[i]
            idx_2 = hash_table.get(rest, -1)
            if idx_2 > -1:
                print (nums, " found: ", [i, idx_2])
                return
            hash_table[nums[i]] = i       



s = Solution()
s.twoSum2([2,7,11,15], 9)
s.twoSum2([3,2,4], 6)
s.twoSum2([3, 3], 6)
s.twoSum2([2,7,11,15], 22)




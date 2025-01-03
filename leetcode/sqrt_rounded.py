class Solution(object):
    def mySqrt(self, x):
        """
        :type x: int
        :rtype: int
        """

        if x == 0:
            return 0
        if x == 1 or x == 2 or x == 3:
            return 1;
        
        min_ = 2
        max_ = x // 2

        self.find(x, min_, max_)


    
    def find(self, x: int, min_, max_) -> int:
        mid = min_ + (max_ - min_) / 2

        if mid * mid == x:
            return mid
        
        


        



x = 4
# Output: 2


x = 8
# Output: 2
# Explanation: The square root of 8 is 2.82842..., and since we round it down to the nearest integer, 2 is returned.
 
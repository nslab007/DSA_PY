class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        
        """
          This solution is using dynamic programming with memoization like Fibonacci number.
            This solution could be implemented using recursion too by passing the hashtable as parameter of the recursive function.
        """
        map_ = {1: 1, 2: 2}
        for i in range(3, n + 1):
            if i not in map_: # is it used ?
                map_[i] = map_[i - 1] + map_[i - 2]

        return map_[n]











s = Solution()

n = 2
# Output: 2
"""
Explanation: There are two ways to climb to the top.
1. 1 step + 1 step
2. 2 steps
"""
print("max combination for n=", n, " is equal to : ", s.climbStairs(n))

n = 3
# Output: 3
"""
Explanation: There are three ways to climb to the top.
1. 1 step + 1 step + 1 step
2. 1 step + 2 steps
3. 2 steps + 1 step
"""
print("max combination for n=", n, " is equal to : ", s.climbStairs(n))



n = 0
print("max combination for n=", n, " is equal to : ", s.climbStairs(n))

n = 1
print("max combination for n=", n, " is equal to : ", s.climbStairs(n))

n = 4
print("max combination for n=", n, " is equal to : ", s.climbStairs(n))

n = 5
print("max combination for n=", n, " is equal to : ", s.climbStairs(n))

n = 6
print("max combination for n=", n, " is equal to : ", s.climbStairs(n))
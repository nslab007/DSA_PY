class Solution:

    """
    Top scorer in leetcode : 


    We just need to check if the number has been smet in the past, if it's the case => FALSE
    Or if the number = 1 => TRUE

    """
    def isHappy(self, n: int) -> bool:
        hashmap_memory = {}
        m = n
        while True:
            s = str(m)
            m = 0

            for k in s:
                m += int(k) ** 2

            if m == 1:
                return True
        
            if m in hashmap_memory:
                return False
            
            hashmap_memory[m] = 1

    



s = Solution()


n = 19
print("is ", n, " happy  ? ", s.isHappy(n))
# Output: true
# Explanation:
# 12 + 92 = 82
# 82 + 22 = 68
# 62 + 82 = 100
# 12 + 02 + 02 = 1


n = 2
# Output: false
print("is ", n, " happy  ? ", s.isHappy(n))
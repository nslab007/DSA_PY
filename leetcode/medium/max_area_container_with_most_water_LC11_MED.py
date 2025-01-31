from typing import List


class Solution:
    """
    
    Initialize two pointers LEFT (leftmost) and RIGHT (rightmost)

    Move the pointer pointing the smaller value to the center, 
        If they're the same, move LEFT (or RIGHT, its not important)
    
    
    """
    def maxArea(self, height: List[int]) -> int:
        i = 0
        j = len(height) - 1Ò

        max_ = 0
        while i < j:
            current = (j - i) * min(height[i], height[j])
            if current > max_:
                max_ = current
            
            if height[i] <= height[j]:
                i += 1
            else:
                j -= 1 


        return max_




s = Solution()
height = [1,8,6,2,5,4,8,3,7]
# Output: 49
# Explanation: The above vertical lines are represented by array [1,8,6,2,5,4,8,3,7]. In this case, the max area of water (blue section) the container can contain is 49.
print(height, " max water = ", s.maxArea(height=height))




height = [1,1]
# Output: 1
print(height, " max water = ", s.maxArea(height=height))



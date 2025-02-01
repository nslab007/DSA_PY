class Solution:
    def intToRoman_LEETCODE_topSCORER(self, num):
        """
        :type num: int
        :rtype: str
        """
        nums = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
        strings = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V",
                   "IV", "I"]
        ans = ""
        for i in range(len(nums)):
            while num >= nums[i]:
                ans += strings[i]
                num -= nums[i]
        return ans




    def intToRoman(self, num: int) -> str: 

        """
        This hashmap is stored by MULTIPLIER LEVEL as a number can be represented as : 

        ... n3 * 10^3 + n2 * 10^2 + n1 * 10^1 + n0 * 10^0

        """
        hashmap_per_multiplier_order = {
            0: { # between 1 and 9
                 1: "I",
                 5: "V"
            },
            1: { # between 10 and 100
                1: "X",
                5: "L" 
            },
            2 : { # between 100 and 1000
                 1: "C",
                 5: "D"
            },
            3: { # more tham 1000
                1: "M"    
            }
        }
        
        """
        This is the core of this algorithm : 
        Check per level in the hashmap filled by level

        """
        def get_direct_value(n: int, multiplier: int) -> str:
            if n == 0:
                return []
            
            local_output = []


            if n == 4: 
                """
                if n == 4, so we know that 4 => IV, but level should be applied
                """
                local_output.append(hashmap_per_multiplier_order[multiplier][1])
                local_output.append(hashmap_per_multiplier_order[multiplier][5])
            
            elif n == 9:
                """
                if n == 9, so we know that 9 => IX, but level should be applied
                """
                local_output.append(hashmap_per_multiplier_order[multiplier][1])
                local_output.append(hashmap_per_multiplier_order[multiplier + 1][1])

            else:
                """
                n is not 4 and not 9
                """
                remainder_by_5 = n % 5
                quotient_by_5 = n // 5
                
                """ if the quotient is more than 1 if divided by 5 => the number itself is greater than 5 """
                if quotient_by_5 == 1: # 5 <= n <= 8
                    local_output.append(hashmap_per_multiplier_order[multiplier][5])
                
                """ for each value left, append unit value """
                for _ in range(remainder_by_5):
                    local_output.append(hashmap_per_multiplier_order[multiplier][1]) 

            return local_output           


        remainder = 0
        quotient = num

        output = []

        order = 0

        """
        apply the decomposition ... n3 * 10^3 + n2 * 10^2 + n1 * 10^1 + n0 * 10^0
        """
        while quotient > 0:
            remainder = quotient % 10
            quotient = quotient // 10
            loc_output = get_direct_value(remainder, order)
            output = loc_output + output # concatenate and add new value at beginning
            order += 1


        return ''.join(output)



                        
    
    
    











s = Solution()




num = 3749
print(num, " as roman = ", s.intToRoman(num=num))
# Output: "MMMDCCXLIX"

# Explanation:

# 3000 = MMM as 1000 (M) + 1000 (M) + 1000 (M)
#  700 = DCC as 500 (D) + 100 (C) + 100 (C)
#   40 = XL as 10 (X) less of 50 (L)
#    9 = IX as 1 (I) less of 10 (X)
# Note: 49 is not 1 (I) less of 50 (L) because the conversion is based on decimal places





num = 58
print(num, " as roman = ", s.intToRoman(num=num))

# Output: "LVIII"

# Explanation:

# 50 = L
#  8 = VIII





num = 1994
print(num, " as roman = ", s.intToRoman(num=num))

# Output: "MCMXCIV"

# Explanation:
# 1000 = M
#  900 = CM
#   90 = XC
#    4 = IV
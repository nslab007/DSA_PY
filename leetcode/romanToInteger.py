class Solution(object):
    def romanToInt(self, s: str) -> int:
        """
        :type s: str
        :rtype: int
        """

        reference = {
            "I": 1, 
            "V": 5, 
            "X": 10, 
            "L": 50, 
            "C": 100, 
            "D": 500, 
            "M": 1000
        }
        i = 0
        j = 1
        final_sum = 0

        input_length = len(s)
        while j < input_length:
            if reference[s[i]] >= reference[s[j]]:
                final_sum += reference[s[i]]
                i += 1
                j += 1
            else:
                current_value = reference[s[j]] - reference[s[i]]
                final_sum += current_value
                i += 2
                j += 2
        
        if i < input_length: 
            final_sum += reference[s[i]]

        return final_sum
        # I II III IV V VI VII VIII IX X XI XII
        #       M       CM      XC      IV
        # =>    1000    900     90      4  
        # 
        #       L       VIII     
        # =>    50      8



    def romanToInt_number_one_on_leetcode(self, s):
        roman_data = {
            "I" : 1,
            "V" : 5,
            "X" : 10,
            "L" : 50,
            "C" : 100,
            "D" : 500,
            "M" : 1000
        }
        number = 0
        try:
            i = 0
            while i < len(s):
                # addition
                if roman_data[s[i]] >= roman_data[s[i + 1]]:
                    number += roman_data[s[i]]
                    i += 1
                elif roman_data[s[i]] <= roman_data[s[i + 1]]:
                   new_num = roman_data[s[i + 1]] - roman_data[s[i]]
                   number += new_num
                   i += 2
        except IndexError:
            number += roman_data[s[i]]
        return number

        


s = Solution()
print("this is my code: ---------------------------")
print("III (3) to number =", s.romanToInt("III"))
print("LVIII (58) to number =", s.romanToInt("LVIII"))
print("MCMXCIV (1994) to number =", s.romanToInt("MCMXCIV"))
print("MDC X C V (1695) to number =", s.romanToInt("MDCXCV"))


print("this is leetcode number one : ---------------------------")
print("III (3) to number =", s.romanToInt_number_one_on_leetcode("III"))
print("LVIII (58) to number =", s.romanToInt_number_one_on_leetcode("LVIII"))
print("MCMXCIV (1994) to number =", s.romanToInt_number_one_on_leetcode("MCMXCIV"))
print("MDC X C V (1695) to number =", s.romanToInt_number_one_on_leetcode("MDCXCV"))


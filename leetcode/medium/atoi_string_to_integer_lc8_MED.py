class Solution:
    def myAtoi(self, s: str) -> int:   
        hashmap = {
            "0" : 0,
            "1" : 1,
            "2" : 2,
            "3" : 3,
            "4" : 4,
            "5" : 5,
            "6" : 6,
            "7" : 7,
            "8" : 8,
            "9" : 9
        }

        sign = 0
        i = 0

        while i < len(s):
            if s[i] == " ":
                i += 1
            else:
                break

        if len(s) - i == 0:
            return 0
        
        k = s[i]
        if k == "-":
            sign = -1
            i += 1
        elif k =="+":
            sign = 1
            i += 1
        elif s[i] in hashmap:
            sign = 1
        else:
            return 0
        
        temp_output = []
        while i < len(s):
            if s[i] in hashmap:
                temp_output.append(hashmap[s[i]])
                i += 1
            else:
                break
        
        if len(temp_output) == 0:
            return 0
        
        output = 0
        multiplier = 0

        for i in range(len(temp_output) - 1, -1, -1):
            output += temp_output[i] * (10 ** multiplier)
            multiplier += 1
        output = output * sign


        """
        
        MIN_VAL = -2**31
        MAX_VAL = 2**31 -1
        
        """
        
        if output < -2147483648:
            return -2147483648
        
        if output > 2147483647:
            return 2147483647
        return output









so = Solution()

s = "42"
# Output: 42
print(s, " as integer = ", so.myAtoi(s))

# Explanation:

# The underlined characters are what is read in and the caret is the current reader position.
# Step 1: "42" (no characters read because there is no leading whitespace)
#          ^
# Step 2: "42" (no characters read because there is neither a '-' nor '+')
#          ^
# Step 3: "42" ("42" is read in)
#            ^



s = " -042"
# Output: -42
print(s, " as integer = ", so.myAtoi(s))



# Explanation:

# Step 1: "   -042" (leading whitespace is read and ignored)
#             ^
# Step 2: "   -042" ('-' is read, so the result should be negative)
#              ^
# Step 3: "   -042" ("042" is read in, leading zeros ignored in the result)
#                ^

s = "1337c0d3"
# Output: 1337
print(s, " as integer = ", so.myAtoi(s))




# Explanation:

# Step 1: "1337c0d3" (no characters read because there is no leading whitespace)
#          ^
# Step 2: "1337c0d3" (no characters read because there is neither a '-' nor '+')
#          ^
# Step 3: "1337c0d3" ("1337" is read in; reading stops because the next character is a non-digit)
#              ^

s = "0-1"
# Output: 0
print(s, " as integer = ", so.myAtoi(s))




# Explanation:

# Step 1: "0-1" (no characters read because there is no leading whitespace)
#          ^
# Step 2: "0-1" (no characters read because there is neither a '-' nor '+')
#          ^
# Step 3: "0-1" ("0" is read in; reading stops because the next character is a non-digit)
#           ^

s = "words and 987"
# Output: 0
print(s, " as integer = ", so.myAtoi(s))




# Explanation:

# Reading stops at the first non-digit character 'w'.




s = ""
# Output: 0
print(s, " as integer = ", so.myAtoi(s))



s = " "
# Output: 0
print(s, " as integer = ", so.myAtoi(s))


s = "a"
# Output: 0
print(s, " as integer = ", so.myAtoi(s))



s = "1"
# Output: 0
print(s, " as integer = ", so.myAtoi(s))




s = "     +1"
# Output: 0
print(s, " as integer = ", so.myAtoi(s))
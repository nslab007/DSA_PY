class Solution:
    def isPalindrome(self, s: str) -> bool:
        len_s = len(s)
        if len_s == 0 or len_s == 1:
            return True
        start = 0
        stop = len_s - 1
        while start <= stop:
            if not self.isValidCharacter(s[start]):
                start += 1
                continue
            if not self.isValidCharacter(s[stop]):
                stop -= 1
                continue

            """
            As the comparison is case insensitive, 
            we have to use projection from capital letters to lowercases letters
            A = 65, a = 97
            a - A = 32 => 32 is the shift betwen capital and lowerscases equivalents

            Corner case :
            zero = 48, P = 80 => also = 32
            """
            if  ord(s[start]) == ord(s[stop]):
                start += 1
                stop -= 1
                continue 
            # numeric values dont need the shift, it applies only on alphabets
            elif ord(s[start]) != 48 and ord(s[stop]) != 48 and \
                (ord(s[start]) - 32 == ord(s[stop]) or ord(s[start]) == ord(s[stop]) - 32):
                start += 1
                stop -= 1
                continue
            else:
                return False
        return True
            

    
    def isValidCharacter(self, c: chr) -> bool:
        zero = 48
        nine = 57

        A = 65
        Z = 90

        a = 97
        z = 122
    
        ascii_code = ord(c)

        if ascii_code >= zero and ascii_code <= nine or \
            ascii_code >= A and ascii_code <= Z or \
            ascii_code >= a and ascii_code <= z:
            return True
        return False 






so = Solution()
s = "A man, a plan, a canal: Panama"
# Output: true
# Explanation: "amanaplanacanalpanama" is a palindrome.
print(s, " is valid palindrome ? ", so.isPalindrome(s))


s = "race a car"
# Output: false
# Explanation: "raceacar" is not a palindrome.
print(s, " is valid palindrome ? ", so.isPalindrome(s))


s = " "
# Output: true
# Explanation: s is an empty string "" after removing non-alphanumeric characters.
# Since an empty string reads the same forward and backward, it is a palindrome.
print(s, " is valid palindrome ? ", so.isPalindrome(s))



s = "0P"
# Output: false
# Explanation: s is an empty string "" after removing non-alphanumeric characters.
# Since an empty string reads the same forward and backward, it is a palindrome.
print(s, " is valid palindrome ? ", so.isPalindrome(s))



s = ".P"
# Output: true
# Explanation: s is an empty string "" after removing non-alphanumeric characters.
# Since an empty string reads the same forward and backward, it is a palindrome.
print(s, " is valid palindrome ? ", so.isPalindrome(s))


class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if len(haystack) == 0:
            return -1
        if len(needle) == 0:
            return 0

        """ Create a map of each character """
        hash_map = {}

        for i in range(0, len(haystack)):
            if haystack[i] not in hash_map:
                hash_map[haystack[i]] = []
            hash_map[haystack[i]].append(i)
        
        """ only pick the characters equal to the first character of the search value """
        if needle[0] not in hash_map:
            return -1

        starting_character_vector = hash_map[needle[0]]

        """ 
            IMPORTANT 
            Filter all possible starting character and eliminate those indexes are beyond the limit of the size of 
            haystack.
            eg : for missisipi, we know that len("mississipi")=10, so each indexes > 9 are eliminated
                 and we only compare the last possible word, as we know that if one of the middles value is 
                 > 9, then the last word will be > 9 too.

            [
                1   4   7   9     <---- first character of the word 
                2   5   8   10
                3   6   9   11
                4   7   10  12
                5   8   11  13    <---- last character of the word
            ]

        """
        starting_character_vector = [i for i in starting_character_vector if i + len(needle) <= len(haystack)]
        
        for i in starting_character_vector:
            """ we know that at [0] we already have the starting character"""

            last_visited_index = 0
            for j in range(0, len(needle)):
                last_visited_index = j + i

                if needle[j] != haystack[last_visited_index]:
                    last_visited_index = -1
                    break

            if last_visited_index == len(needle) - 1 + i:
                return i
        return -1





    """ This approach is not working for complex cases """
    def strStr_not_working_NOTWORGING(self, haystack: str, needle: str) -> int:
        
        if len(haystack) == 0:
            return -1
        if len(needle) == 0:
            return 0

        i = 0
        start_word = needle[0]
        word_index = -1
        start_index = -1
        last_known_index_of_start = -1
        while i < len(haystack):                   
            if haystack[i] == start_word and (word_index < 0 or haystack[i] != needle[word_index]):
                start_index = i                
                word_index = 1
                if word_index >= len(needle):
                    return start_index 
            elif haystack[i] == needle[word_index]:
                word_index += 1        
                if word_index >= len(needle):
                    return start_index           
            else:
                start_index = -1
                word_index = -1        
            i += 1        
        return -1        
            





"""

[1, 7]
[2, 8]
[3, 9]
"""

s = Solution()


haystack = "mississippi"
needle = "issip"
print("Index of \"", needle, "\" in \"", haystack, "\" = ", s.strStr(haystack=haystack, needle=needle))

haystack = "abc"
needle = "c"
print("Index of \"", needle, "\" in \"", haystack, "\" = ", s.strStr(haystack=haystack, needle=needle))

haystack = "aaaaa"
needle = "bba"
print("Index of \"", needle, "\" in \"", haystack, "\" = ", s.strStr(haystack=haystack, needle=needle))

haystack = "mississippi"
needle = "issip"
print("Index of \"", needle, "\" in \"", haystack, "\" = ", s.strStr(haystack=haystack, needle=needle))

haystack = "a"
needle = "a"
print("Index of \"", needle, "\" in \"", haystack, "\" = ", s.strStr(haystack=haystack, needle=needle))

haystack = "hello"
needle = "ll"
print("Index of \"", needle, "\" in \"", haystack, "\" = ", s.strStr(haystack=haystack, needle=needle))

haystack = "sadbutsad"
needle = "sad"
print("Index of \"", needle, "\" in \"", haystack, "\" = ", s.strStr(haystack=haystack, needle=needle))

haystack = "leetcode"
needle = "leeto"
print("Index of \"", needle, "\" in \"", haystack, "\" = ", s.strStr(haystack=haystack, needle=needle))

haystack = "sabdbutsab sad"
needle = "sad"
print("Index of \"", needle, "\" in \"", haystack, "\" = ", s.strStr(haystack=haystack, needle=needle))

haystack = ""
needle = "sad"
print("Index of \"", needle, "\" in \"", haystack, "\" = ", s.strStr(haystack=haystack, needle=needle))

haystack = "sadbutsad"
needle = ""
print("Index of \"", needle, "\" in \"", haystack, "\" = ", s.strStr(haystack=haystack, needle=needle))

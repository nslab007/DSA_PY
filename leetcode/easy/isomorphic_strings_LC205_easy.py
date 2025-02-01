class Solution:
    """
    
    This solution uses two hashmaps as :
        We need to check both s -> t and t -> s in order to make sure there's no repetition
    
    After that we just need to verify if the match per index is mapping to the same value

    """
    def isIsomorphic(self, s: str, t: str) -> bool:
        memory_direct = {}
        memory_reversed = {}
        for i in range (0, len(s)):
            if s[i] in memory_direct:
                existing_match = memory_direct[s[i]]
                if existing_match != t[i]:
                    return False
            elif t[i] in memory_reversed:
                existing_match = memory_reversed[t[i]]
                if existing_match != s[i]:
                    return False
            else:
                memory_direct[s[i]] = t[i]
                memory_reversed[t[i]] = s[i]

        return True






so = Solution()

s = "egg" 
t = "add"
print("Are ", s, " and ", t, "isomorphic ? ", so.isIsomorphic(s, t))

# Output: true

# Explanation:

# The strings s and t can be made identical by:

# Mapping 'e' to 'a'.
# Mapping 'g' to 'd'.







s = "foo"
t = "bar"
print("Are ", s, " and ", t, "isomorphic ? ", so.isIsomorphic(s, t))

# Output: false

# Explanation:

# The strings s and t can not be made identical as 'o' needs to be mapped to both 'a' and 'r'.










s = "paper"
t = "title"
print("Are ", s, " and ", t, "isomorphic ? ", so.isIsomorphic(s, t))

# Output: true




s = "badc"
t = "baba"
print("Are ", s, " and ", t, "isomorphic ? ", so.isIsomorphic(s, t))




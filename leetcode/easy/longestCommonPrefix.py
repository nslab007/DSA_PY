
class Solution(object):
    def longestCommonPrefix(self, strs) -> str:
        """
        :type strs: List[str]
        :rtype: str
        """

        if len(strs) == 0:
            return ""
        if len(strs) == 1:
            return strs[0]
        
        common_prefix = []
        i = 0
        while True:
            if len(strs[0]) == 0 or len(strs[0]) <= i:
                return "".join(common_prefix)
            
            current_prefix = strs[0][i]
            for input_index in range(1, len(strs)):
                if i >= len(strs[input_index]):
                    return "".join(common_prefix)
                if current_prefix != strs[input_index][i]:
                    return "".join(common_prefix)

            common_prefix.append(current_prefix)
            i += 1

        return "".join(common_prefix)



    """
    This solution is supposing that the first letter is the longest prefix at first
    Then reduce it repeatedly if not
    """
    def longestCommonPrefix_number_one_from_leetcode(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        pre = strs[0]
        for word in strs:
            while not word.startswith(pre):
                pre = pre[:-1]
        return pre


s = Solution()
strs = ["flower","flow","flight"]
print("input: ", strs, "common: ", s.longestCommonPrefix(strs=strs))
strs = ["dog","racecar","car"]
print("input: ", strs, "common: ", s.longestCommonPrefix(strs=strs))
strs = [""]
print("input: ", strs, "common: ", s.longestCommonPrefix(strs=strs))
strs = ["flower","flower","flower","flower"]
print("input: ", strs, "common: ", s.longestCommonPrefix(strs=strs))

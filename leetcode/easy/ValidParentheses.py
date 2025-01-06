class Solution:
    def isValid(self, s: str) -> bool:
        openers = ["(", "[", "{"]
        closers = [")", "]", "}"]

        stack = []
        for i in range(0, len(s)):
            if s[i] in openers:
                stack.append(s[i])
            elif s[i] in closers:
                if not stack:
                    return False
                top = stack.pop()
                if s[i] == ")" and top =="(" or s[i] == "]" and top == "[" or s[i] == "}" and top == "{":
                    continue
                return False
            else:
                return False
        if len(stack) > 0:
            return False
        return True



    def isValid_leetcode_number_one_1(self, s: str) -> bool:
        if len(s) < 2:
            return False
        stack = []
        n = len(s)

        check = {")":"(","}":"{","]":"["}

        i = 0

        while i < n:
            char = s[i]

            if char in "([{":
                stack.append(char)
            else:
                if not stack :
                    return False
                else:
                    popped = stack.pop()
                    if popped != check[char]:
                        return False

            i +=1
        
        return not stack


    def isValid_leetcode_number_one_2(self, s: str) -> bool:
        hashmap = {")": "(", "}": "{", "]": "["}
        stk = []

        for c in s:
            if c not in hashmap:
                stk.append(c)
            else:
                if not stk:
                    return False
                else:
                    popped = stk.pop()
                    if popped != hashmap[c]:
                        return False

        return not stk

# Time Complexity: O(n)
# Space Complexity: O(n)
        



s = Solution()


input_ = "()"
print("Is valid of ", input_, "=", s.isValid_leetcode_number_one_2(input_))

input_ = "()[]{}"
print("Is valid of ", input_, "=", s.isValid_leetcode_number_one_2(input_))

input_ = "(]"
print("Is valid of ", input_, "=", s.isValid_leetcode_number_one_2(input_))

input_ = "([])"
print("Is valid of ", input_, "=", s.isValid_leetcode_number_one_2(input_))

input_ = "["
print("Is valid of ", input_, "=", s.isValid_leetcode_number_one_2(input_))






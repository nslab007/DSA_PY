class Solution:
    def addBinary(self, a: str, b: str) -> str:
        max_ = 0

        min_seq = ""
        max_seq = ""
        len_a = len(a)
        len_b = len(b)

        if len_a > len_b:
            max_ = len_a
            max_seq = a
            min_seq = b
        else:
            max_ = len_b
            max_seq = b
            min_seq = a

        output = ""

        q = 0

        delta = abs(len_a - len_b)
        limit = delta - 1
        for i in range(max_ - 1,  limit, -1):
            if max_seq[i] == min_seq[i - delta]:
                if max_seq[i] == "1":
                    if q == 1:
                        output = "1" + output
                    else:
                        output = "0" + output
                    q = 1
                else:
                    output = str(q) + output        
                    q = 0            
            else :
                if q == 1:
                    output = "0" + output
                    q = 1
                else:
                    output = "1" + output
                    q = 0


        for i in range(limit, -1, -1):
            str_q = str(q)
            if max_seq[i] == str_q:
                if str_q == "1":
                    output = "0" + output
                    q = 1
                else:
                    output = "0" + output
                    q = 0
            else:
                output = "1" + output
                q = 0

        if q == 1:
            output = "1" + output

        return output




s = Solution()

a = "11"
b = "1"
# Output: "100"
print(a, " + ", b, " = ", s.addBinary(a=a, b=b))


a = "1010"
b = "1011"
# Output: "10101"
print(a, " + ", b, " = ", s.addBinary(a=a, b=b))


a = "0"
b = "0"
# Output: "0"
print(a, " + ", b, " = ", s.addBinary(a=a, b=b))


a = "1"
b = "1"
# Output: "0"
print(a, " + ", b, " = ", s.addBinary(a=a, b=b))




a = "1"
b = "1111"
# Output: "0"
print(a, " + ", b, " = ", s.addBinary(a=a, b=b))
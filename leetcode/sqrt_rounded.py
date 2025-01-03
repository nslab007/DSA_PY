class Solution(object):
    def mySqrt(self, x):
        """
        :type x: int
        :rtype: int
        """

        if x == 0:
            return 0
        if x == 1 or x == 2 or x == 3:
            return 1
        
        min_ = 2

        # we know that it wont never be greater than the half of the value
        # eg: x=91, the half is 45, even 45 * 45 will be largely greater than 91
        max_ = x // 2

        return "while loop:", self.find_rounded_square_using_while_loop(x, min_, max_), "recursion:", self.find_rounded_square_using_recursion(x, min_, max_)


    def find_rounded_square_using_while_loop(self, x: int,  min_: int, max_: int):
        while max_ - min_ > 1:
            mid = min_ + (max_ - min_) // 2

            mid_square = mid * mid

            if x == mid_square:
                return mid
            elif x < mid_square:
                max_ = mid
            else:
                min_ = mid        

        # if min equal max, so if min^2 is less than the target so it is the result, or its min + 1
        # or if theres only one value between min and max
        # this is the core of the solution
        min_squared = min_ * min_
        if min_squared == x:
            return min_
        elif min_squared < x:
            return min_
        else:
            return min_ + 1
        

    
    def find_rounded_square_using_recursion(self, x: int, min_, max_) -> int:
        mid = min_ + (max_ - min_) // 2

        mid_square = mid * mid

        # if min equal max, so if min^2 is less than the target so it is the result, or its min + 1
        # or if theres only one value between min and max
        # this is the core of the solution
        if max_ - min_ <= 1: 
            min_squared = min_ * min_
            if min_squared == x:
                return min_
            elif min_squared < x:
                return min_
            else:
                return min_ + 1

        if x == mid_square:
            return mid
        elif x < mid_square:
            max_ = mid
        else:
            min_ = mid
        
        return self.find_rounded_square_using_recursion(x , min_, max_)
        
        


        


s = Solution()

x = 4
# Output: 2
print("rounded square of ", x, "is equal to ", s.mySqrt(x))

x = 8
# Output: 2
# Explanation: The square root of 8 is 2.82842..., and since we round it down to the nearest integer, 2 is returned.
print("rounded square of ", x, "is equal to ", s.mySqrt(x))

 
x = 0
# Output: 2
print("rounded square of ", x, "is equal to ", s.mySqrt(x))

x = 1
# Output: 2
print("rounded square of ", x, "is equal to ", s.mySqrt(x))

x = 2
# Output: 2
print("rounded square of ", x, "is equal to ", s.mySqrt(x))

x = 16
# Output: 2
print("rounded square of ", x, "is equal to ", s.mySqrt(x))

x = 17
# Output: 2
print("rounded square of ", x, "is equal to ", s.mySqrt(x))

x = 24
# Output: 2
print("rounded square of ", x, "is equal to ", s.mySqrt(x))

x = 80
# Output: 2
print("rounded square of ", x, "is equal to ", s.mySqrt(x))
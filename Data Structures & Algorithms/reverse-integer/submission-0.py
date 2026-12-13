class Solution:
    def reverse(self, x: int) -> int:
        MAX = 2**31 - 1
        MIN = -2**31

        max_div,max_mod = MAX // 10, MAX % 10
        min_div,min_mod = int(MIN / 10), int(math.fmod(MIN,10))

        result = 0

        while x:
            digit = int(math.fmod(x,10))
            x = int(x / 10)

            if (result > max_div or (result == max_div and digit >= max_mod)):
                return 0
            if (result < min_div or (result == min_div and digit <= min_mod)):
                return 0
            
            result = (result * 10) + digit
        
        return result

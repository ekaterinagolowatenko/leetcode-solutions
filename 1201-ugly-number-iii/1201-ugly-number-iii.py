import math
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def count(x):
            return x // a + x // b + x//c - x // math.lcm(a, b) - x // math.lcm(a, c) - x // math.lcm(b,c) + x // math.lcm(a, b,c)
        left = 1
        right = 2 * 10**9
        while left < right:
            mid = (left+right)//2
            if count(mid) >= n:
                right=mid
            else:
                left = mid+1
        return left
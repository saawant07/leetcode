class Solution(object):
    def mySqrt(self, x):
        """
        :type x: int
        :rtype: int
        """
        low = 0
        high = x
        while high >= low:
            mid = low + (high-low)//2
            if mid * mid == x:
                return int(mid)
            elif mid * mid > x:
                high = mid -1
            else:
                low= mid + 1
        return high
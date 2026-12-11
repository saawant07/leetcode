class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        low = 0
        high = len(height)-1
        max_area = 0

        while high > low:

            breadth = high - low
            minimum = min(height[low],height[high])
            current = breadth * minimum

            if current > max_area:
                max_area = current
            
            if height[low] < height[high]:
                low+=1
            else:
                high-=1

        return max_area
class Solution(object):
    def twoSum(self, numbers, target):
        low = 0
        high = len(numbers)-1
        while high > low:
            if numbers[low] + numbers[high] == target:
                return (low+1,high+1)
                break

            elif numbers[low] + numbers[high] > target:
                high-=1
            else:
                low+=1
        return result

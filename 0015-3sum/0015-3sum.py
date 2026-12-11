class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        nums = sorted(nums)
        result = []

        for i in range(len(nums) - 2):

            low = i + 1
            high = len(nums) - 1

            while low < high:

                if nums[i] + nums[low] + nums[high] == 0:
                    triplet = [nums[i], nums[low], nums[high]]

                    if triplet not in result:
                        result.append(triplet)

                    low += 1
                    high -= 1

                elif nums[i] + nums[low] + nums[high] > 0:
                    high -= 1

                else:
                    low += 1

        return(result)

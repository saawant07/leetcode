class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        prefix =[]
        suffix =[]
        result=[]

        multiply=1
        for i in nums:
            prefix.append(multiply)
            multiply*=i
            
        multiply =1
        for i in reversed(nums):
            suffix.append(multiply)
            multiply*=i
        suffix.reverse()
        for i in range(len(nums)):
            result.append(prefix[i] * suffix[i])
        return result

class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        result={}
        for i in nums:
            if i not in result:
                result[i]=0
            result[i]+=1
        for i in result.keys():
            if result[i] == max(result.values()):
                return i

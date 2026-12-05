class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        result =False
        chk=set(nums)
        if len(nums)!=len(chk):
            result = True
        return result  
        


        
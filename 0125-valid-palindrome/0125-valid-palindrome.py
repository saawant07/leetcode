class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        clean = ""
        for i in s:
            if i.isalnum():
                clean+=i.lower()



        low = 0
        high = len(clean)
        result = True
        while high>low:
            if clean[low] != clean[high-1]:
                result = False
                break
            else:
                high-=1
                low+=1
        return result
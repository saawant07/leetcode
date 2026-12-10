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
        if clean[::-1]==clean:
            return True
        else:
            return False
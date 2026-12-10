class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        stack =[]
        result =True
        pair = {'(':')','[':']','{':'}'}
        for i in s:
            if i in pair:
                stack.append(i)
            else:
                if not stack:
                    return False
                top = stack.pop()
                if i != pair[top]:
                    result = False
        return result and len(stack) == 0
class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        freq={}
        for i in nums:
            freq[i] = freq.get(i,0) + 1

        result = []

        for i in range(k):
            maximum = max(freq.values())

            for j in freq:
                if freq[j] == maximum:
                    result.append(j)
                    del freq[j]
                    break
        return result


        
            

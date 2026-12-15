class Solution(object):
    def searchMatrix(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
     

        low = 0
        high = len(matrix)-1

        while high >= low:
            mid = low + (high-low)//2
            if matrix[mid][0]<= target <= matrix[mid][-1]:
                l=0
                h=len(matrix[mid])-1
                while l <=h:
                    m= l+(h-l)//2
                    if target == matrix[mid][m]:
                        return True
                        break
                    elif matrix[mid][m] <target:
                        l=m+1
                    else:
                        h=m-1
                        
                    
                else:
                    return False
                break
            elif target > matrix[mid][-1]:
                low = mid+1
            else:
                high = mid - 1
                
        return False    
            

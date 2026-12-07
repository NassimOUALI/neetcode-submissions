class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        n = len(matrix)
        m = len(matrix[0])
        
        top = 0
        bottom = n - 1
        lookup_row = -1
        while top <= bottom:
            row = (top + bottom) // 2
            if matrix[row][0] <= target <= matrix[row][m - 1]:
                lookup_row = row
                break
            elif target > matrix[row][m - 1]:
                top = row + 1
            else:
                bottom = row - 1
                
        if lookup_row == -1:
            return False
            
        left = 0
        right = m - 1
        while left <= right:
            col = (left + right) // 2
            if target == matrix[lookup_row][col]:
                return True
            elif target > matrix[lookup_row][col]:
                left = col + 1
            else:
                right = col - 1
                
        return False
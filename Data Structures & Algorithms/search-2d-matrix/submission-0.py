class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row = 0
        col = 0
        n = len(matrix)
        m = len(matrix[0])
        lookup_row = n-1
        while row < n-1:
            if matrix[row + 1][0] > target:
                lookup_row = row
                break
            row += 1
        while col < m:
            if target == matrix[lookup_row][col]:
                return True
            col+=1
        return False
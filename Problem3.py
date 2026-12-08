# Time Complexity : O(m + n)
# Space Complexity : O(1)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. We start at the top-right element (can also start from bottom-left) and we check if the current element is the target and return True if found.
#          2. Second condition checks if the current value is greater than the target, if it is, that means we need to go left in the same row until we find a value smaller than target.
#          3. Once a column is found, we increment the row until we find an element equal to or greater than the current. Repeat this until whole matrix is scanned.


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS = len(matrix)
        COLS = len(matrix[0])
        r = 0
        c = COLS - 1

        while r < ROWS and c >= 0:
            if matrix[r][c] == target:
                return True
            elif matrix[r][c] > target:
                c -= 1
            else:
                r += 1
        return False
class Solution:
    def searchMatrix(self, matrix, target):
        # I start from the top-right corner of the matrix.
        # If the current number is bigger than the target, I move left.
        # If it is smaller, I move down until I find the target or run out of rows or columns.

        rows = len(matrix)
        cols = len(matrix[0])

        row = 0
        col = cols - 1

        while row < rows and col >= 0:
            if matrix[row][col] == target:
                return True

            elif matrix[row][col] > target:
                col -= 1

            else:
                row += 1

        return False


# Time Complexity: O(m + n) - At each step, we eliminate one row or column.
# Space Complexity: O(1) - Only a few variables are used.
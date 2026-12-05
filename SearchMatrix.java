/*
* TC: O(m+n)
* SC:O(1)
*
* Approach :
* at any time the top right and bottom left element will have lower elemet on left higher element below or lower element above and higer element on the right
* which helps us reduce the search space
* */

class SearchMatrix {
    public boolean searchMatrix(int[][] matrix, int target) {
        int m = matrix.length;
        int n = matrix[0].length;

        int r = 0;
        int c = n - 1;
        while (r < m && c >= 0) {
            if (matrix[r][c] == target) {
                return true;
            } else if (target < matrix[r][c]) {
                c--;
            } else {
                r++;
            }
        }
        return false;
    }
}
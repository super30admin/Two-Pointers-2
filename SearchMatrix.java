// Time Complexity : O(M+N)
// Space Complexity : O(1)
// Did this code successfully run on Leetcode :yes
// Approach: Start from either bottom-left or top-right element, because one adjacent element will be smaller
// and one element will be greater.

class Solution {
    public boolean searchMatrix(int[][] matrix, int target) {
        int row = matrix.length - 1;
        int col = 0;

        while(row >= 0 && col < matrix[0].length){
            if(matrix[row][col] == target){
                return true;
            }
            //if target is greater than we will iterate down that is increment the col
            else if(matrix[row][col] < target){
                col++;
            }
            //if target is smaller than we will iterate decrement the row
            else{
                row--;
            }
        }
        return false;
    }
}
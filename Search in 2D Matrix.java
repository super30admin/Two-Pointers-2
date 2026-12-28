// Time Complexity : O(m + n), where m is the number of rows and n is the number of columns
// Space Complexity : O(1)
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No problems faced


// Your code here along with comments explaining your approach
// Every row is sorted from left to right and every column from top to bottom, and I use both facts.
// I start at the top right corner, where the values to my left are smaller and the values below me are bigger.
// If the current value is my target, I return true.
// If my target is smaller, the whole column below is too big as well, so I move left.
// If my target is bigger, everything to the left in this row is too small, so I move down.
// If I go outside the matrix, my target isn't there, so I return false.
class Solution {
    public boolean searchMatrix(int[][] matrix, int target) {
        int i=0,j=matrix[0].length-1;
        while(i>=0 && i<matrix.length && j>=0 && j<=matrix[0].length-1){
            if(matrix[i][j]==target){
                return true;
            }
            else if(target <matrix[i][j]){
                j--;
            }
            else{
                i++;
            }
        }
        return false;
    }
}

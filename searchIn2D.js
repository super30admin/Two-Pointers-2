/**
 * @param {number[][]} matrix
 * @param {number} target
 * @return {boolean}
 */
var searchMatrix = function(matrix, target) {
    // start with bottom left side 
    r=matrix.length-1;
    c=0;

    while(r>=0 && c< matrix[0].length) {
        if(matrix[r][c] === target) {
            return true;
        } else if (target > matrix[r][c]) {
            // move towards right
            c++;
        } else {
            r--
        }
    }
    return false;
};
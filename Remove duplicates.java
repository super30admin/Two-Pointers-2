// Time Complexity : O(n), where n is the number of elements in nums
// Space Complexity : O(1)
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No problems faced


// Your code here along with comments explaining your approach
// My array is already sorted, so all the copies of a number sit next to each other.
// I use i to read through the array and pos to mark where I should write the next number I keep.
// I use count to track how many times I have seen the current number in a row.
// The first element starts my count at 1.
// If the number is the same as the one before it, I increase count, otherwise I reset it to 1.
// I copy the number to pos only when count is 2 or less, so extra copies get skipped.
// At the end, pos is the new length, and the first pos elements are my answer.
class Solution {
    public int removeDuplicates(int[] nums) {
        int i=0;
        int pos=0;
        int count=0;
        while(i<nums.length){
            if(i==0){
                
                count++;
            }
            if(i!=0 && nums[i]==nums[i-1]){
                count++;
            }
            
            if(i!=0 &&nums[i]!=nums[i-1]){
                count=1;
                
            }
            
            if(count<=2){
                nums[pos]=nums[i];
                pos++;
            }
            i++;

        }
        return pos;
    }
}

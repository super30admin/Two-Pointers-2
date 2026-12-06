// Time Complexity : O(N)
// Space Complexity : O(1)
// Did this code successfully run on Leetcode :yes
// Approach: scan the sorted array with fast, use slow to write only the first two occurrences of each number, and return slow as the new length.
class Solution {
    public int removeDuplicates(int[] nums) {
        int count = 1;
        int slow = 1;

        for(int fast = 1; fast < nums.length; fast++){
            if(nums[fast] == nums[fast-1]){
                count++;
            }else{
                count = 1;
            }
            // if current element is less than 2 assign to slow value
            if(count <= 2){
                nums[slow] = nums[fast];
                slow++;
            }
        }
        return slow;
    }
}
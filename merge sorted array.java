// Time Complexity : O(m + n), where m and n are the number of elements to merge from nums1 and nums2
// Space Complexity : O(1)
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No problems faced


// Your code here along with comments explaining your approach
// nums1 already has empty space at the end, so I merge from the back and don't need an extra array.
// If I merged from the front, I would overwrite values in nums1 that I still need.
// I use l1 for the last real element of nums1, l2 for the last element of nums2, and counter for the position I'm filling.
// I compare the two values, put the bigger one at counter, and move that pointer back.
// If nums2 still has elements left, I copy them over.
// If only nums1 has elements left, I do nothing, because they are already in the right place.
class Solution {
    public void merge(int[] nums1, int m, int[] nums2, int n) {
        int l1=m-1,l2=n-1,counter=m+n-1;
        while(l1>=0 && l2>=0){
            if(nums1[l1]>nums2[l2]){
                nums1[counter]=nums1[l1];
                l1--;
            }
            else{
                nums1[counter]=nums2[l2];
                l2--;
            }
            counter--;
        }
        while(l2>=0){
            nums1[counter]=nums2[l2];
            counter--;
            l2--;
        }

    }
}

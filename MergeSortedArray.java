// Time Complexity : O(M+N)
// Space Complexity : O(1)
// Did this code successfully run on Leetcode :yes
// Approach: using three pointers to fill nums1 from right to left, placing the larger remaining value each time
// copy any leftover values from nums2

class Solution {
    public void merge(int[] nums1, int m, int[] nums2, int n) {
        int p1 = m-1;
        int p2 = n-1;
        int p3 = nums1.length-1;

        while(p1 >= 0 && p2 >= 0){
            if(nums1[p1] >= nums2[p2]){
                nums1[p3] = nums1[p1];
                p1--;
            }
            else{
                nums1[p3] = nums2[p2];
                p2--;
            }
            p3--;
        }
        while(p2 >= 0){
            nums1[p3] = nums2[p2];
            p2--;
            p3--;
        }
    }
}
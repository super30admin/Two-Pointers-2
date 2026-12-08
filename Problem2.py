# Time Complexity : O(m + n)
# Space Complexity : O(1)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Use 3 pointers, p1 tracks current nums1 element, p2 tracks nums2 and p3 tracks the write index.
#          2. We compare the nums1 and nums2 elements from the end and write where p3 pointer currently sits and move the pointer p1 or p2, whichever was written at the p3 pointer.
#          3. By the end, there might be a case where all nums1 were processed and nums2 wasn't because it had smaller elements, to accomodate that we check if p2 pointer is out of bounds or not.

class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        p1 = m - 1
        p2 = n - 1
        p3 = m + n - 1

        while p1 >= 0 and p2 >= 0:
            if nums1[p1] >= nums2[p2]:
                nums1[p3] = nums1[p1]
                p1 -= 1
            else:
                nums1[p3] = nums2[p2]
                p2 -= 1
            p3 -= 1
        
        while p2 >= 0:
            nums1[p3] = nums2[p2]
            p2 -= 1
            p3 -= 1

        

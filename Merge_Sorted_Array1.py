# Time Complexity : O(m+n)
# Space Complexity : o(1) 
# Did this code successfully run on Leetcode :Yes 


#Intutuion( Two pinters)
#Start filling nums1 from the back using two pointers from end of nums1's filled part.
#At each step, we place the larger of the two elements at p and q and  move that pointer backwards respectively.
#if anything is left in nums2, we copy it directly into nums1.

class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        p=m-1
        q=n-1

       for i in range(m+n-1,-1,-1):
            if p>=0 and q>=0 and nums1[p]>=nums2[q] :
                nums1[i]=nums1[p]
                p-=1
            elif p>=0 and q>=0 and nums2[q]>nums1[p] :
                nums1[i]=nums2[q]
                q-=1

        while(q>=0):
            nums1[q]=nums2[q]
            q-=1


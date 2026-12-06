# Time Complexity : O(n)
# Space Complexity : o(1) 
# Did this code successfully run on Leetcode :Yes 


#Intutuion( Two pinters)
#We use two pointers: fast scan and slow to overwrite allowed elements.
#We count and allow each  to appear at most k times.
#we place it in the right position using the slow.
class Solution:
    def removeDuplicates(self, nums):
        k = 2
        slow = 0
        fast = 0
        count = 0

        while fast < len(nums):
            if fast != 0 and nums[fast] == nums[fast - 1]:
                count += 1
            else:
                count = 1

            if count <= k:
                nums[slow] = nums[fast]
                slow += 1

            fast += 1

        return slow

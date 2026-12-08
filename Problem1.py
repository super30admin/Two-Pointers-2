# Time Complexity : O(n)
# Space Complexity : O(1)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Use two pointers and start both at index 2 since first two elements are always valid.
#          2. i pointer always sits at the beginning of the invalid part of the array to be written with a valid j index value.
#          3. Whenever i - 2 value is not equivalent to current j that means we have found a value that is either the second copy or a new number.

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        i = 2
        for j in range(2, n):
            if nums[j] != nums[i-2]:
                nums[i] = nums[j]
                i += 1
        return i

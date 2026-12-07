#Problem 1

# Initialize left and right pointers at 0.
# For each group of duplicates, count how many there are by advancing r.
# Write min(2, count) copies of the element starting at position l.
# Advance l accordingly and move to the next group.
# Return l as the new length.


#T: O(n)
#S: O(1)


class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        l, r = 0, 0

        while r < len(nums):
            count = 1
            while r +1 < len(nums) and nums[r] == nums[r+1]:
                count += 1
                r += 1

            for i in range(min(2, count)):
                nums[l] = nums[r]
                l += 1

            r += 1

        return l
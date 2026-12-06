class Solution:
    def removeDuplicates(self, nums):
        # I use one pointer to keep track of where the next valid number should go.
        # Since the array is sorted, I only need to check the number two positions behind.
        # If the current number is different, or it has appeared less than twice, I add it.

        k = 0

        for num in nums:
            if k < 2 or num != nums[k - 2]:
                nums[k] = num
                k += 1

        return k


# Time Complexity: O(n) - We go through the array once.
# Space Complexity: O(1) - We modify the array in place.
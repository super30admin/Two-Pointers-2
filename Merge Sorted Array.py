#Problem 2

# Initialize last to the last index of nums1.
# While both m > 0 and n > 0: Compare nums1[m - 1] and nums2[n - 1].
# Place the larger value at nums1[last] and decrement the corresponding pointer.
# Decrement last.
# If any elements remain in nums2, copy them to nums1.

#T: O(m+n)
#S: O(1)


class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        last = len(nums1) -1

        while m >0 and n >0:
            if nums1[m-1] > nums2[n-1]:
                nums1[last] = nums1[m-1]
                m -= 1

            else:
                nums1[last] = nums2[n-1]
                n -= 1

            last -= 1

        while n > 0:
            nums1[last] = nums2[n-1]
            n -= 1
            last -= 1
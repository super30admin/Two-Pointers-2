class Solution:
    def merge(self, nums1, m, nums2, n):
        # I start from the end of both arrays so I don't overwrite existing numbers.
        # I compare the largest remaining numbers and place the bigger one at the end of nums1.
        # I continue until all elements from nums2 are added.

        i = m - 1
        j = n - 1
        k = m + n - 1

        while i >= 0 and j >= 0:
            if nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1

            k -= 1

        while j >= 0:
            nums1[k] = nums2[j]
            j -= 1
            k -= 1


# Time Complexity: O(m + n) - Each element is processed at most once.
# Space Complexity: O(1) - We merge directly into nums1.
class Solution(object):
    def merge(self, nums1, m, nums2, n):
        i = 0
        j = 0
        idx = 0

        res = [0] * (m + n)

        while i < n and j < m:
            if nums2[i] <= nums1[j]:
                res[idx] = nums2[i]
                idx += 1
                i += 1
            else:
                res[idx] = nums1[j]
                idx += 1
                j += 1

        while j < m:
            res[idx] = nums1[j]
            idx += 1
            j += 1

        while i < n:
            res[idx] = nums2[i]
            idx += 1
            i += 1

        nums1[:] = res

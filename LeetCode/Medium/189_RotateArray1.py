"""
Problem Link : https://leetcode.com/problems/rotate-array/
Platform     : LeetCode
Difficulty   : Medium
"""

class Solution(object):
    def rotate(self, nums, k):
        n = len(nums)
        tmp = [0] * n
        for i in range(n):
            tmp[(i + k) % n] = nums[i]

        nums[:] = tmp
        

class Solution(object):
    def maxSubArray(self, nums):
        n=len(nums)
        best=nums[0]
        res=nums[0]

        for i in range(1,n):
            v1=best+nums[i]
            v2=nums[i]
            best=max(v1,v2)
            res=max(res,best)
        return res
        

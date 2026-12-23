class Solution(object):
    def isPalindrome(self, x):
        num=x
        res=0

        while num>0:
            last=num%10
            res=(res*10)+last
            num=num//10
        return x==res
        

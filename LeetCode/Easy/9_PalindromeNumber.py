"""
Problem Link : https://leetcode.com/problems/palindrome-number/
Platform     : LeetCode
Difficulty   : Easy
"""

class Solution(object):
    def isPalindrome(self, x):
        num=x
        res=0

        while num>0:
            large=num%10
            res=(res*10)+large
            num=num//10
        
        if x==res:
            return True
        else:
            return False
        

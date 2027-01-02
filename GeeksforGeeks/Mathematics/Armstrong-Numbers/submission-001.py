class Solution:
    def armstrongNumber(self, n: int) -> bool:
        # code here
        num=n
        lod=len(str(n))
        total=0
        
        while num>0:
            last=num%10
            total=total+(last**lod)
            num=num//10
            
        if total==n:
            return True
        else:
            return False

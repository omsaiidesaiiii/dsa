class Solution(object):
    def rotateString(self, s, goal):
        temp=s+s

        if len(s)==len(goal):
            if goal in temp:
                return True
            else:
                return False
        return False
        

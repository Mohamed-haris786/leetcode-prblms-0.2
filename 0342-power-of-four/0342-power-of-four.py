class Solution(object):
    def isPowerOfFour(self, n):
        """
        :type n: int
        :rtype: bool
        """
        x=0
        while 4**x<=n:
            if 4**x==n:
                return True
            else:
                x+=1
        else:
            return False
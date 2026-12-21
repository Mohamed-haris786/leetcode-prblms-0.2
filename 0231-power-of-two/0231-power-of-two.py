class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        i=0
        if n<0:
            return False
        while 2**i<=n:
            if 2**i==n:
                return True
            else:
                i+=1
        else:
            return False
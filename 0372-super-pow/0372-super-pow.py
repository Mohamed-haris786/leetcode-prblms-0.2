class Solution(object):
    def superPow(self, a, b):
        """
        :type a: int
        :type b: List[int]
        :rtype: int
        """
        leng=len(b)-1
        n=1
        t=0
        for i in b:
            n=10**leng*i
            t+=n
            leng-=1
        return pow(a, t,1337)

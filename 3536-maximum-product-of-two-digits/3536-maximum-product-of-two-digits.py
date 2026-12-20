class Solution(object):
    def maxProduct(self, n):
        """
        :type n: int
        :rtype: int
        """
        lst=[]
        while n!=0:
            t=n%10
            lst.append(t)
            n//=10
        t=0
        for i in range(len(lst)):
            for j in range(i+1,len(lst)):
                f=lst[i]*lst[j]
                if t<f:
                    t=f
        return t

class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        if digits[-1]<9:
            digits[-1]+=1
            return digits
        else:
            leng=len(digits)-1
            dgts=[]
            n=0
            for i in digits:
                n+=10**leng*i
                leng-=1
            n+=1
            while n!=0:
                dgts.append(n%10)
                n//=10
            return dgts[::-1]

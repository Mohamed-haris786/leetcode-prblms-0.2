class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        if x>0:
            rev=0
            temp=x
            while temp!=0:
                digit=temp%10
                rev=rev*10+digit
                temp//=10
            if x==rev:
                return True
            else:
                return False
        elif x==0:
            return True
        else:
            return False
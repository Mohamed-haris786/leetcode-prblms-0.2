class Solution(object):
    def firstUniqChar(self, s):
        """
        :type s: str
        :rtype: int
        """
        data={}
        for i in s:
            if i in data:
                data[i]+=1
            else:
                data[i]=1
        for i in s:
            if data[i]==1:
                return s.index(i)
        else:
            return -1
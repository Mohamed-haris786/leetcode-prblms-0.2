class Solution(object):
    def strStr(self, haystack, needle):
        """
        :type haystack: str
        :type needle: str
        :rtype: int
        """
        lst=[]
        for i in range(len(haystack)):
            t=haystack[i:i+len(needle)]
            if t==needle:
                return i
        else:
            return -1
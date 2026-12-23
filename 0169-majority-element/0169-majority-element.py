class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        
        data={}
        for i in nums:
            if i in data:
                data[i]+=1
            else:
                data[i]=1
        leng=len(nums)//2
        for key in data:
            if data[key]>leng:
                return key
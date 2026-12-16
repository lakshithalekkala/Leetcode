class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n=len(nums)
        m=n//3
        seen={}
        for i in nums:
            if i in seen:
                seen[i]+=1
            else:
                seen[i]=1
        li=[]
        for i in seen:
            if seen[i]>m:
                li.append(i)
        return li
            
    

                
        
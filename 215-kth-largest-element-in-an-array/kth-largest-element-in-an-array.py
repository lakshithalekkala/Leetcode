class Solution(object):
    def findKthLargest(self, seen, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """

        """
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i]>nums[j]:
                    nums[i],nums[j]=nums[j],nums[i]
        seen=set()
        for i in nums:
            if i not in seen:
                seen.add(i)
            else:
                return i
        seen1=list(seen)
        return seen1[-2]

        """
        """
        for i in range(len(seen)):
            for j in range(i+1,len(seen)):
                if seen[i]>seen[j]:
                    seen[i],seen[j]=seen[j],seen[i]
        return seen[-k]
        """

        seen.sort()
        return seen[-k]
        
        
        

        
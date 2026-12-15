import bisect
class Solution(object):
    def searchRange(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
    
        x=bisect.bisect_left(nums,target)
        if x == len(nums) or nums[x] != target:
            return [-1, -1]
        y=bisect.bisect_right(nums,target)
        return [x,y-1]
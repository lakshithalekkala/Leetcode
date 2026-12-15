class Solution(object):
    def sortedSquares(self, nums):
        """
        left = 0
        right = len(nums) - 1
        result = []

        while left <= right:
            left_square = nums[left] ** 2
            right_square = nums[right] ** 2

            if left_square > right_square:
                result.insert(0, left_square)
                left += 1
            else:
                result.insert(0, right_square)
                right -= 1

        return result
        """
        return sorted([x*x for x in nums ])
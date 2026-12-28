"""
1 1 2 2 3 7
  2 3 4
      i

moves = 1 + 1 + 2 
"""


class Solution:
    def minIncrementForUnique(self, nums: list[int]) -> int:
        nums.sort()
        moves = 0

        for i in range(1, len(nums)):
            if nums[i] <= nums[i - 1]:
                moves += nums[i - 1] - nums[i] + 1
                nums[i] = nums[i - 1] + 1
        
        return moves

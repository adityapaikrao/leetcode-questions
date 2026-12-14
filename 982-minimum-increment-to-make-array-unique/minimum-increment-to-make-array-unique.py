class Solution:
    def minIncrementForUnique(self, nums: list[int]) -> int:
        """
        1 2 2 

        1 1 2 2 3 7
          1 1 2 2
          2 3 4 5 
        """
        nums.sort()
        incr = 0

        for i in range(1, len(nums)):
            if nums[i] <= nums[i - 1]:
                incr += (nums[i - 1] - nums[i] + 1)
                nums[i] += (nums[i - 1] - nums[i] + 1)
        
        return incr

        
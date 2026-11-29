class Solution:
    def minimumReplacement(self, nums: list[int]) -> int:
        """
        3 9 3
          i

        prev = 3
        - need to split 6 st max(splits) <= 3 & min(splits) is as max as possible
        -9 -> 6, 3-> 3, 3, 3 => 2 operations == 3 splits

        what if 10? -> 7, 3 -> 4, 3, 3 -> 1, 3, 3, 3 or 2, 2, 3, 3
        splits = ceil(10 // 3) = 4
        min = 10 // 4 = 2

        what if 12? -> 9, 3 -> 6, 3, 3 -> 3, 3, 3, 3
        splits = ceil(12 / 3) = 4
        min = 12 // 4 = 3
        """
        n = len(nums)
        prev = nums[-1]
        ops = 0
        for i in range(n - 1, -1, -1):
            if nums[i] > prev:
                splits = (nums[i] // prev) + (1 if nums[i] % prev else 0)
                prev = nums[i] // splits
                ops += (splits - 1)
            else:
                prev = nums[i]
        
        return ops


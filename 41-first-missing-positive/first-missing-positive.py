class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        """
        [3, 4, -1, 1]

        """
        i = 0
        n = len(nums)
        while i < n:
            if nums[i] <= 0 or nums[i] > n: 
                i += 1
                continue

            if nums[i] != i + 1:
                correct_idx = nums[i] - 1
                if nums[correct_idx] == nums[i]: 
                    i += 1
                    continue
                nums[correct_idx], nums[i] = nums[i], nums[correct_idx]
            else:
                i += 1

        for i in range(n):
            if nums[i] != i + 1:
                return i + 1
        
        return n + 1
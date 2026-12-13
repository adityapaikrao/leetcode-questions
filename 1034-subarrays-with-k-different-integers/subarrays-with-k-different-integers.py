class Solution:
    def subarraysWithKDistinct(self, nums: list[int], k: int) -> int:
        """
        [1, 2, 1, 2, 3]
                  i
                     j 
        
        at most k num = 1 + 2 + 3 + 4 + 2 = 12
        at most k -1 num = 1 + 1 + 1 + 1 + 1 = 5
        counts = {1:2, 2:1}

        at most k = exactly k + exactly k -1 + ....
        at most k-1 = exactly k - 1 + exactly k -2 + ...

        exactly k = at most k - at most (k - 1)

        1 2 1
        i
              j
            
        [1, 2]

        """
        n = len(nums)

        def atMostk(k: int) -> int:
            if k == 0:
                return 0
            count = 0
            i = 0
            counts = {}
            for j in range(n):
                counts[nums[j]] = counts.get(nums[j], 0) + 1
                while i < j and len(counts) > k:
                    counts[nums[i]] -= 1
                    if counts[nums[i]] == 0:
                        del counts[nums[i]]
                    i += 1
                count += (j - i + 1)
            return count
        
        return atMostk(k) - atMostk(k - 1)


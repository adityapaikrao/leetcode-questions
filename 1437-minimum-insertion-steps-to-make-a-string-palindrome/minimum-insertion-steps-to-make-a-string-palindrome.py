class Solution:
    def minInsertions(self, s: str) -> int:
        """
        l e e t c o d e

        
        """
        def minDistance(word1: str, word2: str) -> int:
            n, m = len(word1), len(word2)
            dp = [m - j for j in range(m + 1)]
            for i in range(n-1, -1, -1):
                new_dp = [0] * (m + 1)
                new_dp[m] = n - i
                for j in range(m-1, -1, -1):
                    if word1[i] == word2[j]:
                        new_dp[j] = dp[j + 1]
                    else:
                        new_dp[j] = 1 + min(
                            new_dp[j + 1],
                            dp[j]
                        )
                dp = new_dp
            return dp[0]
        
        
        return minDistance(s, s[::-1]) // 2
        
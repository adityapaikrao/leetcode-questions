class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        """
        s e a 
        e a t

        if word1[i] == word2[j]: return solve(i + 1, j + 1)
        else:
            return min(solve(i + 1, j), solve(i, j + 1))
        """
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

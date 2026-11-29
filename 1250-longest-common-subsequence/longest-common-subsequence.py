class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        """
        a b c d e
        i
        a c e
        j

        if text1[i] == text2[j]: return 1 + solve(text1[i + 1:], text2[j + 1:])
        else:
            return max(solve(i + 1, j) or solve(i, j + 1))
        """
        n, m = len(text1), len(text2)

        # def solve(i, j) -> int:
        #     if i == n or j == m:
        #         return 0
            
        #     if text1[i] == text2[j]:
        #         return 1 + solve(i + 1, j + 1)
        #     else:
        #         return max(solve(i + 1, j), solve(i, j + 1))
        
        # return solve(0, 0)

        dp = [0] * (m + 1)
        for i in range(n - 1, -1, -1):
            new_dp = [0] * (m + 1)
            for j in range(m -1, -1, -1):
                if text1[i] == text2[j]:
                    new_dp[j] = 1 + dp[j + 1]
                else:
                    new_dp[j] = max(
                        dp[j], 
                        new_dp[j + 1]
                    )
            dp = new_dp
        
        return dp[0]
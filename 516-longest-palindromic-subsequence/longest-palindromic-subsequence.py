class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        text1 = s
        text2 = s[::-1]
        
        n, m = len(text1), len(text2)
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
class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        """
        r a b b b i t
          i
        r a b b i t
        j

        if s[i] == t[j]:
             return solve(i + 1, j + 1) + solve(i + 1, j)
        else:
            return solve(i + 1, j)

        """
        n, m = len(s), len(t)

        # def solve(i, j) -> int:
        #     if j == m:
        #         return 1
        #     if i == n:
        #         return 0
            
        #     answer = solve(i + 1, j)
        #     if s[i] == t[j]:
        #         answer += solve(i + 1, j + 1)
        #     return answer
        
        # return solve(0, 0)

        dp = [0] * (m + 1)
        dp[-1] = 1
        
        for i in range(n-1, -1, -1):
            new_dp = [0] * (m + 1)
            new_dp[-1] = 1
            for j in range(m-1, -1, -1):
                new_dp[j] = dp[j]
                if s[i] == t[j]:
                    new_dp[j] += dp[j+1]
            dp = new_dp
        
        return dp[0]

            
        
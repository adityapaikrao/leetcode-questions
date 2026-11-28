class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        pattern = []
        for char in p:
            if char == "*" and pattern and pattern[-1] == "*":
                continue
            pattern.append(char)
        p = ''.join(pattern)

        n, m = len(s), len(p)
        # memo = {}

        if m == 0:
            return n == 0
        
        all_stars = [p[-1] == "*"] 
        for idx in range(m - 2, -1, -1):
            all_stars.append(all_stars[-1] and p[idx] == "*")
        all_stars.reverse()

        # def solve(i: int, j: int) -> bool:
        #     if (i, j) in memo: return memo[(i, j)]
        #     if i == n:
        #         return j == m or all_stars[j]
        #     if j == m:
        #         return False
            
        #     if s[i] == p[j] or p[j] == '?':
        #         memo[(i, j)] = solve(i + 1, j + 1)
        #         return memo[(i, j)]
        #     else:
        #         if p[j] == '*':
        #             memo[(i, j)] = solve(i + 1, j) or solve(i, j + 1)
        #             return memo[(i, j)]
        #     memo[(i, j)] = False
        #     return memo[(i, j)] 
        
        # return solve(0, 0)

        dp = [[False] * (m + 1) for _ in range(n + 1)]
        for j in range(m):
            dp[-1][j] = all_stars[j]
        dp[-1][m] = True


        for i in range(n - 1, -1, -1):
            for j in range(m - 1, -1, -1):
                if s[i] == p[j] or p[j] == '?':
                    dp[i][j] = dp[i + 1][j + 1]
                else:
                    if p[j] == '*':
                        dp[i][j] = dp[i + 1][j] or dp[i][j + 1]

        return dp[0][0]        

            
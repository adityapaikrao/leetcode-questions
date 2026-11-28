class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        """
        a c 
            i
        * c
            j
        
        
        if i == len(s):
            return all chars in p[j + 1] == '*'?


        if s[i] == p[j] or p[j] == '?': return solve(i + 1, j + 1)
        else: 
            if p[j] == '*': return solve(i + 1, j) or solve(i + 1, j + 1)
            else: return False
            
        """
        
        pattern = []
        for char in p:
            if char == "*" and pattern and pattern[-1] == "*":
                continue
            pattern.append(char)
        p = ''.join(pattern)

        n, m = len(s), len(p)
        memo = {}

        if m == 0:
            return n == 0
        
        all_stars = [p[-1] == "*"] 
        for idx in range(m - 2, -1, -1):
            all_stars.append(all_stars[-1] and p[idx] == "*")
        all_stars.reverse()

        pattern = []

        def solve(i: int, j: int) -> bool:
            if (i, j) in memo: return memo[(i, j)]
            if i == n:
                return j == m or all_stars[j]
            if j == m:
                return False
            
            if s[i] == p[j] or p[j] == '?':
                memo[(i, j)] = solve(i + 1, j + 1)
                return memo[(i, j)]
            else:
                if p[j] == '*':
                    memo[(i, j)] = solve(i + 1, j) or solve(i, j + 1)
                    return memo[(i, j)]
            memo[(i, j)] = False
            return memo[(i, j)] 
        
        return solve(0, 0)

            
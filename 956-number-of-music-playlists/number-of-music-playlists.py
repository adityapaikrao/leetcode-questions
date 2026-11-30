class Solution:
    def numMusicPlaylists(self, n: int, goal: int, k: int) -> int:
        """
        3 songs [1, 2, 3]
        3 to listen k = 1
        _ _ _
        1 2 3

        n = 4 goal = 5 k = 2
        A B C D

        5    4   3     2.   1 
        A -> B -> C -> D -> B -> C  
             C    D    A    A    A
             D  
        B
        C
        D
        
        """
        MOD = int(1e9 + 7)

        @cache
        def solve(curr_goal, num_unique) -> int:
            if curr_goal == goal:
                return int(num_unique == n)
            
            result = 0
            # choose a new song
            if n - num_unique > 0:
                result += (n - num_unique) * solve(curr_goal + 1, num_unique + 1)
            # choose a already chosen song
            if num_unique - k > 0:
                result += (num_unique - k) * solve(curr_goal + 1, num_unique)
            
            return result
        
        return solve(0, 0) % MOD
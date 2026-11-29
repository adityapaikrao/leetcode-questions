class Solution:
    def countPalindromicSubsequence(self, s: str) -> int:
        n = len(s)
        left_freq = defaultdict(int)
        right_freq = defaultdict(int)
        for char in s:
            right_freq[char] += 1

        right_freq[s[0]] -= 1
        if right_freq[s[0]] == 0: del right_freq[s[0]]
        left_freq[s[0]] += 1

        seen = set()
        count = 0
        for i in range(1, n - 1):
            right_freq[s[i]] -= 1
            if right_freq[s[i]] == 0: del right_freq[s[i]]
            for char in right_freq:
                if char not in left_freq: continue
                new_string = char + s[i] + char
                if new_string not in seen:
                    seen.add(new_string)
                    count += 1
            
            left_freq[s[i]] += 1
        
        return count
                

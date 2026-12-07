"""
. . H b H . . H H 

H . H . 
. H H .
. H . H
H . . H

"""


class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        if n == 1:
            return 0 if hamsters[0] != 'H' else -1
        if n == 2: 
            count = hamsters.count('H')
            if count == 2:
                return -1
            elif count == 1:
                return 1
            else:
                return 0
        
        hamsters = list(hamsters)
        i = 0
        buckets = 0
        for i in range(n - 2):
            if hamsters[i] == hamsters[i + 2] == 'H':
                if hamsters[i + 1] == 'H':
                    return -1
                buckets += 1
                hamsters[i] = 'F'
                hamsters[i + 2] = 'F'
        
        for i in range(n):
            if hamsters[i] == 'H':
                # try left
                left = hamsters[i - 1] if i > 0 else 'H'
                right = hamsters[i + 1] if i < n - 1 else 'H'
                if left == '.' or right == '.':
                    buckets += 1
                else:
                    return -1
        
        return buckets
        


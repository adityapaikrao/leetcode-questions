class Solution:
    def canBeValid(self, s: str, locked: str) -> bool:
        if len(s) % 2 != 0: return False
        
        opens = []
        openclose = []

        for i in range(len(s)):
            if locked[i] == '0':
                openclose.append(i)
            else:
                if s[i] == '(':
                    opens.append(i)
                else:
                    if opens: opens.pop()
                    elif openclose: openclose.pop()
                    else: return False
        
        while opens and openclose and opens[-1] < openclose[-1]:
            opens.pop()
            openclose.pop()
        
        return len(opens) == 0 and (len(openclose) % 2 == 0)
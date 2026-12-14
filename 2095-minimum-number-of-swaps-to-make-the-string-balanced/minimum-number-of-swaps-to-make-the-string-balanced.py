class Solution:
    def minSwaps(self, s: str) -> int:
        """
        ] [] [

        ] ] ] [ [ [ 
        [ ] ] [ [ ]

        ] ] [ [

        """
        opens = 0
        for char in s:
            if char == "[":
                opens += 1
            else:
                if opens > 0:
                    opens -= 1
        
        return (opens + 1) // 2

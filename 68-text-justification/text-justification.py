class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        """
        lines = []
        ["This", "is", "an", "example", "of", "text", "justification."]
          j                      i
        
        len = 4 
        spaces = 1

        - try fitting in word + spae until we can 
            - track curr_len & curr_spaces used
            - remaining = maxWidth - len - spaces
        
        - if last line:
            line = words with one space
        - else:
            - each space = remaining // spaces
            - extra_spaces = remaining % spaces
            add word + space + extra_space 

        """
        n = len(words)
        i = 0
        lines = []

        while i < n:
            curr_len = len(words[i])
            spaces = 0
            j = i + 1
            # print(f"i: {i}, j: {i + 1}, curr len: {curr_len}, spaces: {spaces}")
            while j < len(words) and curr_len + spaces + 1 + len(words[j]) <= maxWidth:
                # print(f"i: {i}, j: {i + 1}, curr len: {curr_len}, spaces: {spaces}")
                curr_len += len(words[j])
                spaces += 1
                j += 1
            
            if j == len(words) or j == i + 1:
                line = " ".join(words[i:j])
                line += " " * (maxWidth - len(line))
                lines.append(line)
            else:
                remaining = maxWidth - curr_len
                space_len = remaining // spaces
                extra_space = remaining % spaces

                line = ''
                # print(i, j, space_len, extra_space)
                for k in range(i, j):
                    line += words[k]
                    if k != j - 1:
                        line += " " * space_len
                        if extra_space:
                            line += " "
                            extra_space -= 1
                lines.append(line)
            i = j
        
        return lines
                            

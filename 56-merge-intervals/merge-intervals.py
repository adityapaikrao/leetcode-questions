class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        """
        [[1,3],[2,6],[8,10],[15,18]]
        
        [[1,6],[8,10],[15,18],[15,18]]
                                       i
                        p
        
        if i.start > p.end:
            p++
            copy i to p
            i++
        else:
            p.end = max(p.end, i.end)
            i++

        """
        n = len(intervals)
        intervals.sort(key = lambda x:x[0])
        prev = 0
        for i in range(1, n):
            if intervals[i][0] > intervals[prev][1]:
                prev += 1
                intervals[prev] = intervals[i]
            else:
                intervals[prev][1] = max(intervals[prev][1], intervals[i][1])
        
        return intervals[:prev + 1]
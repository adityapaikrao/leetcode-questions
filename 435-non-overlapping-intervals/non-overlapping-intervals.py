class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        """
        [1, 2] [1, 3], [2, 3], [3, 4]

        [1, 7] [2, 3] [3, 4] [4, 5]
                              i
            
        prev = 4
        removals = 1
        if no overlap:
            prev = i.end
            i++
        else:
            removals++
            prev = min(prev.end & curr.end)
            i++

        - remove one which has the lesser end value
        """
        intervals.sort()
        n = len(intervals)
        removals = 0

        prev = intervals[0][1]
        for i in range(1, n):
            if intervals[i][0] >= prev:
                prev = intervals[i][1]
            else:
                removals += 1
                prev = min(intervals[i][1], prev)
        
        return removals


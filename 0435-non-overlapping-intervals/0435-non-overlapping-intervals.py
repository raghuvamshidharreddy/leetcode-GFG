class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x:(x[0],x[1]))
        print(intervals)
        nonOverlappingIntervals=0
        t=intervals[0]
        for i in range(1,len(intervals)):
            curr=intervals[i]
            if curr[0]<t[1]:
                nonOverlappingIntervals+=1
                if curr[1]<t[1]:
                    t=curr
            else:
                t=curr
        return nonOverlappingIntervals
def mergeOverlappingIntervals(intervals):
    # Write your code here.
    if len(intervals) < 2:
        return intervals
    intervals = sorted(intervals, key=lambda x:x[0])
    print(intervals)
    curInt0 = intervals[0][0]
    curInt1 = intervals[0][1]
    outputIntervals = []
    for i in range (1,len(intervals)):
        print(f'curInt0 is {curInt0}, curInt1 is {curInt1}')
        print(f'intervals[i][0] is {intervals[i][0]}, intervals[i][1] is {intervals[i][1]}')
        if intervals[i][0] > curInt1:
            outputIntervals.append([curInt0, curInt1])
            curInt0 = intervals[i][0]
            curInt1 = intervals[i][1]
            continue
        
        if intervals[i][0] <= curInt0:
            curInt0 = intervals[i][0]
        if intervals[i][1] > curInt1:
                curInt1 = intervals[i][1]
    outputIntervals.append([curInt0, curInt1])

    return outputIntervals
        
        
        
intervals = [[89,90], [-10,20],[-50,0], [70,90], [90,91,], [90,95]]
print(mergeOverlappingIntervals(intervals))
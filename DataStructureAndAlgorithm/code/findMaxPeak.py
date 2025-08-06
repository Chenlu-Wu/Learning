# brute force
def longestPeak(array):
    if len(array) < 3:
        return 0
    maxLengthPeak = 0
    for i in range(len(array)):
        peakLength = 0
        increaseFlag = 0
        decreaseFlag = 0
        print(maxLengthPeak)
        for j in range(i + 1,len(array)):
            if(array[j] > array[j-1]):
                increaseFlag = 1
                if(increaseFlag and ~decreaseFlag):
                    peakLength += 1
                else:
                    break
            if(array[j] < array[j-1]):
                decreaseFlag = 1
                if(increaseFlag and decreaseFlag):
                    peakLength += 1
                else:
                    break
            if(array[j] == array[i]):
                break
            
        if(increaseFlag and decreaseFlag and peakLength > maxLengthPeak):
            maxLengthPeak = peakLength
    return maxLengthPeak

array = [1,2,3,3,4,0,10,6,5,-1,-3,2,3]
print(longestPeak(array))
                    

def mergeSortedArray(arr1, arr2):
    newArray = []
    arr1Idx = 0
    arr2Idx = 0
    
    #check input
    if(len(arr1) == 0):
        return arr2
    elif len(arr2) == 0:
        return arr1    
    
    while(arr1Idx < len(arr1) and arr2Idx < len(arr2)):
        if arr1[arr1Idx] <= arr2[arr2Idx]:
            newArray.append(arr1[arr1Idx])
            arr1Idx += 1
        else:
            newArray.append(arr2[arr2Idx])
            arr2Idx += 1
    

    if arr1Idx < len(arr1) - 1:
        newArray = newArray + arr1[arr1Idx:]
    if arr2Idx < len(arr2) - 1:
        newArray = newArray + arr2[arr2Idx:]
        
    return newArray

array1 = [1,3,4,5]
array2 = [2,5,6,7]
print(mergeSortedArray(array1,array2))
        
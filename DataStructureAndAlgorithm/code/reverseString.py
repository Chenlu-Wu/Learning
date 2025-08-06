def reverseString(inputString):
    stringList = list(inputString)
    stringLen= len(stringList)
    for i in range(stringLen//2):
        temp_ith_string = stringList[i]
        stringList[i] = stringList[stringLen - 1 - i]
        stringList[stringLen - 1 - i] = temp_ith_string
    return ''.join(stringList)
        
input = input("Please input a string: ")
print(reverseString(input))
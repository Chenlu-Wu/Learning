def commonCharacters(strings):
    # Write your code here.
    output = []
    charDic = {}

    for string in strings:
        for ele in string:
            if ele not in charDic:
                charDic[ele] = 1
                continue
            else:
                charDic[ele] += 1
                break
    print(f"charDic is {charDic}")
    
    for key in charDic:
        if charDic[key] == len(strings):
            output.append(key)
    return output

strings = ["abc", "bcd", "cbad"]
print(f"output is {commonCharacters(strings)}")

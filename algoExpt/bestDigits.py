def bestDigits(number, numDigits):
    # Write your code here.
    output = []
    rmvNumDigits = 0
    output.append(int(number[0]))
    for i in range(1, len(number)):
        currentNumber = int(number[i])
        while len(output) and currentNumber > output[-1] and rmvNumDigits < numDigits:
            output.pop() 
            rmvNumDigits += 1
            

        output.append(int(number[i]))
        
    return ''.join(map(str, output[:len(number) - numDigits]))

#print(bestDigits("462839", 2))
print(int(-1.5))






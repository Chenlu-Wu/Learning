def sunsetViews(buildings, direction):
    # Write your code here.
    candidatebuildings = []
    startIdx = 0 if direction == 'EAST' else len(buildings) - 1
    step = 1 if direction == 'EAST' else -1

    idx = startIdx
    
    print(f'startIdx is {idx}' )

    while idx >= 0 and idx < len(buildings):
        currentHeight = buildings[idx]
                
        while len(candidatebuildings) > 0 and currentHeight >= buildings[candidatebuildings[-1]]:
            
            print(f"current height is {currentHeight}")
            print(f'last candidate is {candidatebuildings[-1]}')
            print(f'candidate buildings is {candidatebuildings}')
            
            
            candidatebuildings.pop()
        candidatebuildings.append(idx)
        idx += step
    if direction == 'WEST':
        return candidatebuildings[::-1]
    return candidatebuildings


print(sunsetViews([3, 5, 4, 4, 3, 1, 3, 2], 'EAST'))
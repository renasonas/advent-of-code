with open('inputs/day3-trees.txt', 'r') as f:
    treeMap = [list(line.strip()) for line in f]

treeIndexes = []
for i, row in enumerate(treeMap):
    for j, element in enumerate(row):
        if element == '#':
            treeIndexes.append((i,j)) # add the row and column where the tree is at

totalSquares = 0
for i, firstTree in enumerate(treeIndexes):
    j = 1
    while j < (len(treeIndexes) - i):
        secondTree = treeIndexes[i+j]
        # if the left top corner comes before the right top corner
        if ((firstTree[0] <= secondTree[0]) and (firstTree[1] < secondTree[1])):
            # displacement is how much we have to move a point to get another equally distant point
            thirdTree = (firstTree[0] + (secondTree[1] - firstTree[1]), firstTree[1] - (secondTree[0] - firstTree[0]))
            fourthTree = (secondTree[0] + (secondTree[1] - firstTree[1]), secondTree[1] - (secondTree[0] - firstTree[0]))
            if (thirdTree in treeIndexes) and (fourthTree in treeIndexes):
                totalSquares += 1
        j+=1

"""
    treesPerRow = len(treeIndexes)
    if (treesPerRow > 1):
        for j, treeIndex in enumerate(treeIndexes):
            if j == treesPerRow - 1:
                break # stop if we're at the last tree on the list

            treesLeft = treesPerRow - j - 1
            k = 1
            while treesLeft > 0:
                distanceToTree = treeIndexes[j+k] - treeIndexes[j]
                if ((i + distanceToTree) < len(treeMap)): # only check if the row exists
                    leftBottom = treeMap[i + distanceToTree][treeIndex]
                    rightBottom = treeMap[i + distanceToTree][treeIndex + distanceToTree]
                    if (leftBottom == rightBottom == '#'):
                        totalSquares+=1
                k += 1
                treesLeft-=1
"""
                
print(totalSquares)
with open('inputs/day3-trees.txt', 'r') as f:
    treeMap = [list(line.strip()) for line in f]

totalSquares = 0
for i, row in enumerate(treeMap):
    treeIndexes = []
    for j, element in enumerate(row):
        if element == '#':
            treeIndexes.append(j) # add the column where the tree is at
    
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

print(totalSquares)
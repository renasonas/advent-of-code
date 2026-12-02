with open("inputs/day2-colors.txt", "r") as f:
    colors = f.read().strip()

def calculateDistance(list):
    totalDistanceTraveled = 0
    colorPositionsIndex = 0
    for color in list:
        i = colorPositionsIndex + 1
        currentDistanceTraveled = 1
        while True:
            if (i >= n): 
                i -= n
            if (color == colorPositions[i]):
                totalDistanceTraveled += currentDistanceTraveled
                break
            i += 1
            currentDistanceTraveled += 1
        colorPositionsIndex = colorPositions.index(color)

    return totalDistanceTraveled

originalColorsArray = list(colors)

colorPositions = list("roygbv")
n = len(colorPositions)

colorCounts = {'r':0, 'v':0, 'b': 0, 'g':0, 'y':0, 'o':0}
maxDistanceColorsArray = []
for color in originalColorsArray:
    colorCounts[color] += 1
for color, count in colorCounts.items():
    for i in range(count):
        maxDistanceColorsArray.append(color)

print(calculateDistance(originalColorsArray))
print(calculateDistance(maxDistanceColorsArray))
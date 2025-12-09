file = open("../../inputs/input-day9.txt", 'r')
#file = open("../../inputs/dummyInput-day9.txt", 'r')

inputData = file.read()
inputListRows = inputData.split("\n")
#print("Input list rows: ", inputListRows)

# initialize matrix
redTileCoordinatesString = [[" " for i in range(max(len(row) for row in inputListRows))] for j in range(len(inputListRows))]

# Get matrix
for idRow, row in enumerate(inputListRows):
    redTileCoordinatesString[idRow] = row.split(",")
#print("Red tile coordinates string: ", redTileCoordinatesString)

# Convert to integers
redTileCoordinates = [[" " for i in range(max(len(row) for row in redTileCoordinatesString))] for j in range(len(redTileCoordinatesString))]
for idRow, row in enumerate(redTileCoordinatesString):
    for idNum, num in enumerate(row):
        redTileCoordinates[idRow][idNum] = int(num)
#print("Red tile coordinates: ", redTileCoordinates)

# Calculate rectangle areas
rectangleAreas = [[0 for i in range(len(redTileCoordinates))] for j in range(len(redTileCoordinates))]
for i in range(len(redTileCoordinates)):
    for j in range(len(redTileCoordinates[:i])):
        rectangleAreas[i][j] = (abs(redTileCoordinates[i][0]-redTileCoordinates[j][0])+1) * (abs(redTileCoordinates[i][1]-redTileCoordinates[j][1])+1)
#print("Rectangle areas: ", rectangleAreas)

# Find the maximum area
maxArea = 0
for idRow, row in enumerate(rectangleAreas):
    for idArea, area in enumerate(row):
        if area > maxArea:
            maxArea = area
print("Max area: ", maxArea)
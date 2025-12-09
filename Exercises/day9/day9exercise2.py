#file = open("../../inputs/input-day9.txt", 'r')
file = open("../../inputs/dummyInput-day9.txt", 'r')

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

# All red and green tiles = no lines inside the border !!NOT TRUE!!
# Which means no red tiles inside the border in one dimension, and inside or on the border in the other dimension !!ALSO NOT TRUE!!
# Calculate rectangle areas if no lines inside of it
rectangleAreas = [[0 for i in range(len(redTileCoordinates))] for j in range(len(redTileCoordinates))]
for i in range(len(redTileCoordinates)):
    for j in range(len(redTileCoordinates[:i])):
        rectangleValid = True
        for k in range(len(redTileCoordinates)):
            if ((((redTileCoordinates[i][0] <= redTileCoordinates[k][0] <= redTileCoordinates[j][0]) or
                 redTileCoordinates[j][0] <= redTileCoordinates[k][0] <= redTileCoordinates[i][0]) and
                    ((redTileCoordinates[i][1] < redTileCoordinates[k][1] < redTileCoordinates[j][1]) or
                    (redTileCoordinates[j][1] < redTileCoordinates[k][1] < redTileCoordinates[i][1]))) or
                (((redTileCoordinates[i][0] < redTileCoordinates[k][0] < redTileCoordinates[j][0]) or
                  redTileCoordinates[j][0] < redTileCoordinates[k][0] < redTileCoordinates[i][0]) and
                 ((redTileCoordinates[i][1] <= redTileCoordinates[k][1] <= redTileCoordinates[j][1]) or
                  (redTileCoordinates[j][1] <= redTileCoordinates[k][1] <= redTileCoordinates[i][1])))):
                rectangleValid = False
                break
        if rectangleValid:
            rectangleAreas[i][j] = (abs(redTileCoordinates[i][0]-redTileCoordinates[j][0])+1) * (abs(redTileCoordinates[i][1]-redTileCoordinates[j][1])+1)
        else:
            rectangleAreas[i][j] = -1       # -1 now means invalid rectangle
#print("Rectangle areas: ", rectangleAreas)

# Find the maximum area
maxArea = 0
pointAMaxArea = [0, 0]
pointBMaxArea = [0, 0]
for idRow, row in enumerate(rectangleAreas):
    for idArea, area in enumerate(row):
        if area > maxArea:
            maxArea = area
            pointAMaxArea = redTileCoordinates[idRow]
            pointBMaxArea = redTileCoordinates[idArea]
print("Max area: ", maxArea)
print("Point A max area: ", pointAMaxArea)
print("Point B max area: ", pointBMaxArea)
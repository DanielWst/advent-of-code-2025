from matplotlib import pyplot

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
print("Red tile coordinates: ", redTileCoordinates)

xpoints = [0 for i in range(len(redTileCoordinates))]
ypoints = [0 for i in range(len(redTileCoordinates))]
for (idCoords, coords) in enumerate(redTileCoordinates):
    xpoints[idCoords] = coords[0]
    ypoints[idCoords] = coords[1]

extraLine1X = [94737, 94737]
extraLine1Y = [0, 100000]

extraLine2X = [0, 100000]
extraLine2Y = [68081, 68081]

extraLine3X = [0, 100000]
extraLine3Y = [33478, 33478]

pyplot.plot(xpoints, ypoints)
pyplot.plot(extraLine1X, extraLine1Y)
pyplot.plot(extraLine2X, extraLine2Y)
pyplot.plot(extraLine3X, extraLine3Y)
pyplot.show()
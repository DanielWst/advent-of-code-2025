import re

file = open("../../inputs/input-day12.txt", 'r')
#file = open("../../inputs/dummyInput-day12.txt", 'r')
#file = open("../../inputs/dummyInput-day12-2.txt", 'r')

inputData = file.read()

shapes = re.findall("(?<=[0-9]:\n).*\n.*\n.*", inputData)
print("Shapes: ", shapes)

regionSizesString = re.findall("[0-9]+x[0-9]+", inputData)
regionSizesStrings = []
for regionSize in regionSizesString:
    regionSizesStrings.append(regionSize.split("x"))
regionSizes = [[] for i in range(len(regionSizesStrings))]
for idRegionSize, regionSize in enumerate(regionSizesStrings):
    for idDimension, dimension in enumerate(regionSize):
        regionSizes[idRegionSize].append(int(dimension))
print("Region sizes: ", regionSizes)

shapesInRegionsRegexGroups = re.findall("(([0-9]+ )+[0-9]+)", inputData)
shapesInRegionsString = []
for shapesInRegionsGroup in shapesInRegionsRegexGroups:
    shapesInRegionsString.append(shapesInRegionsGroup[0])
shapesInRegionsStrings = [[] for i in range(len(shapesInRegionsString))]
for idShapesInRegion, shapesInRegion in enumerate(shapesInRegionsString):
    shapesInRegionsStrings[idShapesInRegion] = shapesInRegion.split(" ")
shapesInRegions = [[] for i in range(len(shapesInRegionsStrings))]
for idShapesInRegion, shapesInRegion in enumerate(shapesInRegionsStrings):
    for idShapeNum, shapeNum in enumerate(shapesInRegion):
        shapesInRegions[idShapesInRegion].append(int(shapeNum))
print("Shapes in regions: ", shapesInRegions)



# The shapes fit nicely next to each other in a 4-height column.
# Find the best dimension to create those columns.

heightIndices = [0 for i in range(len(regionSizes))]
widthIndices = [0 for i in range(len(regionSizes))]
for i in range(len(regionSizes)):
    if min(regionSizes[i]) % 4 == 0:
        heightIndices[i] = regionSizes[i].index(min(regionSizes[i]))
    elif max(regionSizes[i]) % 4 == 0:
        heightIndices[i] = regionSizes[i].index(max(regionSizes[i]))
    elif min(regionSizes[i]) % 4 == 1:
        heightIndices[i] = regionSizes[i].index(min(regionSizes[i]))
    elif max(regionSizes[i]) % 4 == 1:
        heightIndices[i] = regionSizes[i].index(max(regionSizes[i]))
    elif min(regionSizes[i]) % 4 == 2:
        heightIndices[i] = regionSizes[i].index(min(regionSizes[i]))
    elif max(regionSizes[i]) % 4 == 2:
        heightIndices[i] = regionSizes[i].index(max(regionSizes[i]))
    else:
        heightIndices[i] = regionSizes[i].index(min(regionSizes[i]))

    if heightIndices[i] == 0:
        widthIndices[i] = 1

print("Height indices:", heightIndices)
print("Width indices:", widthIndices)


# Calculate the lengths of the columns and the number of columns
nrColumns = [int(regionSizes[i][heightIndices[i]] / 4) for i in range(len(regionSizes))]
columnLengths = [regionSizes[i][widthIndices[i]] for i in range(len(regionSizes))]
print("Number of columns:", nrColumns)
print("Column lengths:", columnLengths)



# Fit all the shapes in the regions
shapesFitInRegions = [True for i in range(len(regionSizes))]
for i in range(len(shapesInRegions)):


    # Fit shapes 0 and 1
    shape1Left = False      # If there are an odd number of shapes 0 + 1's, we have one left.
    if (shapesInRegions[i][0] + shapesInRegions[i][1]) % 2 == 0:
        nrShapesLeft = shapesInRegions[i][0] + shapesInRegions[i][1]
    else:
        nrShapesLeft = shapesInRegions[i][0] + shapesInRegions[i][1] - 1
        shape1Left = True

    nrFitIntoColumn = 0
    for nrFitIntoColumn in range(0, 58, 2):
        if columnLengths[i] >= nrFitIntoColumn * 3 / 2:       # 2 shapes fit into 3 blocks of width
            continue
        nrFitIntoColumn -= 2
        break
    nrColumnsLeft = nrColumns[i]
    columnSpaceLeft = columnLengths[i]
    for k in range(nrColumns[i]):
        if nrFitIntoColumn <= nrShapesLeft:
            nrShapesLeft -= nrFitIntoColumn
            if nrColumnsLeft >= 0:
                nrColumnsLeft -= 1
            else:
                shapesFitInRegions[i] = False
                break
        else:
            columnSpaceLeft -= nrShapesLeft * 3 / 2
            break
    if not shapesFitInRegions[i]:
        continue


    # Fit shapes 3
    nrShapesLeft = shapesInRegions[i][3]

    nrFitIntoRemainingSpace = 0
    for nrFitIntoRemainingSpace in range(0, 22, 1):
        if columnSpaceLeft >= nrFitIntoRemainingSpace * 2:       # 1 shape fits into 2 blocks of width
            continue
        nrFitIntoRemainingSpace -= 1
        break
    nrShapesLeft -= nrFitIntoRemainingSpace
    nrColumnsLeft -= 1

    nrFitIntoColumn = 0
    for nrFitIntoColumn in range(0, 22, 1):
        if columnLengths[i] >= nrFitIntoColumn * 2:       # 1 shape fits into 2 blocks of width
            continue
        nrFitIntoColumn -= 1
        break

    for k in range(nrColumns[i]):
        if nrFitIntoColumn <= nrShapesLeft:
            nrShapesLeft -= nrFitIntoColumn
            if nrColumnsLeft >= 0:
                nrColumnsLeft -= 1
            else:
                shapesFitInRegions[i] = False
                break
        else:
            columnSpaceLeft -= nrShapesLeft * 2
            break
    if not shapesFitInRegions[i]:
        continue


    # Fit shapes 4
    shape4Left = False      # If there are an odd number of shapes 0 + 1's, we have one left.
    if (shapesInRegions[i][0] + shapesInRegions[i][1]) % 2 == 0:
        nrShapesLeft = shapesInRegions[i][0] + shapesInRegions[i][1]
    else:
        nrShapesLeft = shapesInRegions[i][0] + shapesInRegions[i][1] - 1
        shape1Left = True

    nrFitIntoRemainingSpace = 0
    for nrFitIntoRemainingSpace in range(0, 22, 2):
        if columnSpaceLeft >= nrFitIntoRemainingSpace * 2:       # 2 shape fits into 4 blocks of width
            continue
        nrFitIntoRemainingSpace -= 2
        break
    nrShapesLeft -= nrFitIntoRemainingSpace
    nrColumnsLeft -= 1

    nrFitIntoColumn = 0
    for nrFitIntoColumn in range(0, 22, 2):
        if columnLengths[i] >= nrFitIntoColumn * 2:       # 2 shapes fit into 4 blocks of width
            continue
        nrFitIntoColumn -= 2
        break

    for k in range(nrColumns[i]):
        if nrFitIntoColumn <= nrShapesLeft:
            nrShapesLeft -= nrFitIntoColumn
            if nrColumnsLeft >= 0:
                nrColumnsLeft -= 1
            else:
                shapesFitInRegions[i] = False
                break
        else:
            columnSpaceLeft -= nrShapesLeft * 2
            break
    if not shapesFitInRegions[i]:
        continue


    # Fit shapes 2
    nrShapesLeft = shapesInRegions[i][2]

    nrFitIntoRemainingSpace = 0
    for nrFitIntoRemainingSpace in range(0, 22, 2):
        if columnSpaceLeft >= nrFitIntoRemainingSpace * 2:       # 2 shape fits into 4 blocks of width
            continue
        nrFitIntoRemainingSpace -= 2
        break
    nrShapesLeft -= nrFitIntoRemainingSpace
    nrColumnsLeft -= 1

    nrFitIntoColumn = 0
    for nrFitIntoColumn in range(0, 22, 2):
        if columnLengths[i] >= 3 + 2 * (nrFitIntoColumn -1):       # First shape takes 3 blocks, each subsequent one takes 2
            continue
        nrFitIntoColumn -= 2
        break
    for k in range(nrColumns[i]):
        if nrFitIntoColumn <= nrShapesLeft:
            nrShapesLeft -= nrFitIntoColumn
            if nrColumnsLeft >= 0:
                nrColumnsLeft -= 1
            else:
                shapesFitInRegions[i] = False
                break
        else:
            columnSpaceLeft -= 3 + 2 * (nrShapesLeft -1)
            break
    if not shapesFitInRegions[i]:
        continue


    # Fit shapes 5
    nrShapesLeft = shapesInRegions[i][5]

    nrFitIntoRemainingSpace = 0
    for nrFitIntoRemainingSpace in range(0, 22, 2):
        if columnSpaceLeft >= 3 + 2 * (nrFitIntoRemainingSpace - 1):       # 2 shape fits into 4 blocks of width
            continue
        nrFitIntoRemainingSpace -= 2
        break
    nrShapesLeft -= nrFitIntoRemainingSpace
    nrColumnsLeft -= 1

    nrFitIntoColumn = 0
    for nrFitIntoColumn in range(0, 22, 2):
        if columnLengths[i] >= 3 + 2 * (nrFitIntoColumn - 1):       # First shape takes 3 blocks, each subsequent one takes 2
            continue
        nrFitIntoColumn -= 2
        break
    for k in range(nrColumns[i]):
        if nrFitIntoColumn <= nrShapesLeft:
            nrShapesLeft -= nrFitIntoColumn
            if nrColumnsLeft >= 0:
                nrColumnsLeft -= 1
            else:
                shapesFitInRegions[i] = False
                break
        else:
            columnSpaceLeft -= 3 + 2 * (nrShapesLeft -1)
            break
    if not shapesFitInRegions[i]:
        continue

print("Shapes fit in regions:", shapesFitInRegions)
print("Number of shapes that fit in regions:", sum(shapesFitInRegions))
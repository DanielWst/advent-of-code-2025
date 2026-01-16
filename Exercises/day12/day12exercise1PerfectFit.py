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


# Calculate the number of blocks that each shape uses
nrBlocksInShape = [0 for i in range(len(shapes))]
for i in range(len(shapes)):
    nrBlocksInShape[i] = shapes[i].count('#')
print("Number of blocks in shapes: ", nrBlocksInShape)


# Calculate if the total number of blocks is lower or equal than the region area
areas = [0 for i in range(len(regionSizes))]
totalNrBlocks = [0 for i in range(len(regionSizes))]
blocksFitInArea = [False for i in range(len(regionSizes))]
for i in range(len(regionSizes)):
    areas[i] = regionSizes[i][0] * regionSizes[i][1]
    totalNrBlocks[i] = 0
    for j in range(len(shapesInRegions[i])):
        totalNrBlocks[i] += shapesInRegions[i][j] * nrBlocksInShape[j]
    if totalNrBlocks[i] <= areas[i]:
        blocksFitInArea[i] = True

print("Areas:", areas)
print("TotalNrBlocks:", totalNrBlocks)
print("Blocks fit in area:", blocksFitInArea)


# Calculate the difference between the area and the number of blocks
difAreaBlocks = [0 for i in range(len(areas))]
for i in range(len(areas)):
    difAreaBlocks[i] = areas[i] - totalNrBlocks[i]
print("Difference between area and number of blocks:", difAreaBlocks)


# This gives an upper bound to the answer
print("Number of regions where blocks fit in area:", sum(blocksFitInArea))
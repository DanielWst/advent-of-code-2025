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


# Calculate how many blocks of 3x3 fit in the regions
nrBlocksFitInRegions = [0 for i in range(len(regionSizes))]
for i in range(len(regionSizes)):
    nrColumns = int(regionSizes[i][0] / 3)
    nrRows = int(regionSizes[i][1] / 3)
    nrBlocksFitInRegions[i] = nrColumns * nrRows
print("Number of blocks that fit in the regions: ", nrBlocksFitInRegions)


# Calculate the total number of shapes for each region
nrShapesPerRegion = [sum(shapesInRegions[i]) for i in range(len(shapesInRegions))]
print("Number of shapes in regions: ", nrShapesPerRegion)


# Calculate if the total number of shapes is lower or equal than amount of 3x3 blocks that fit in the regions
shapesFitInRegions = [False for i in range(len(nrShapesPerRegion))]
for i in range(len(nrShapesPerRegion)):
    if nrShapesPerRegion[i] <= nrBlocksFitInRegions[i]:
        shapesFitInRegions[i] = True


# Calculate the difference between the number of 3x3 blocks that fit in the regions and the number of shapes
difNrBlocksFitNrShapes = [0 for i in range(len(nrBlocksFitInRegions))]
for i in range(len(nrBlocksFitInRegions)):
    difNrBlocksFitNrShapes[i] = nrBlocksFitInRegions[i] - nrShapesPerRegion[i]
print("Difference between number of 3x3 blocks that fit in regions and number of shapes:", difNrBlocksFitNrShapes)


# This gives a lower bound to the answer
print("Number of regions where shapes fit:", sum(shapesFitInRegions))
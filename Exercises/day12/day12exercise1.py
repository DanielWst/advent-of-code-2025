import re

#file = open("../../inputs/input-day12.txt", 'r')
#file = open("../../inputs/dummyInput-day12.txt", 'r')
file = open("../../inputs/dummyInput-day12-2.txt", 'r')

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
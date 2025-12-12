import re

#file = open("../../inputs/input-day12.txt", 'r')
file = open("../../inputs/dummyInput-day12.txt", 'r')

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
shapesInRegionsStrings = []
for shapesInRegionsGroup in shapesInRegionsRegexGroups:
    shapesInRegionsStrings.append(shapesInRegionsGroup[0])
shapesInRegionsString = [[] for i in range(len(shapesInRegionsStrings))]
for idShapesInRegion, shapesInRegion in enumerate(shapesInRegionsStrings):
    shapesInRegionsString[idShapesInRegion] = shapesInRegion.split(" ")
shapesInRegions = [[] for i in range(len(shapesInRegionsString))]
for idShapesInRegion, shapesInRegion in enumerate(shapesInRegionsString):
    for idShapeNum, shapeNum in enumerate(shapesInRegion):
        shapesInRegions[idShapesInRegion].append(int(shapeNum))
print("Shapes in regions: ", shapesInRegions)
# file = open("../../inputs/input-day5.txt", 'r')
file = open("../../inputs/dummyInput-day5-2.txt", 'r')

inputData = file.read()
inputList = inputData.split("\n\n")

freshRangesString = inputList[0].split("\n")
freshRanges = [[] for i in range(len(freshRangesString))]
for (idFreshRange, freshRange) in enumerate(freshRangesString):
     rangeLimits = freshRange.split("-")
     freshRanges[idFreshRange] = [int(rangeLimits[0]), int(rangeLimits[1])]

# print(freshRanges)

totalRange = 0
for freshRange in freshRanges:
    totalRange += (freshRange[1] - freshRange[0] + 1)

# Subtract ranges that were counted double
# This is wrong because for example ranges that overlap three times, are subtracted three times instead of two.
for idFreshRange, freshRange in enumerate(freshRanges):
    for idPreviousRange, previousRange in enumerate(freshRanges[0:idFreshRange]):
        if previousRange[0] <= freshRange[0] <= previousRange[1] <= freshRange[1]:
            totalRange -= (previousRange[1] - freshRange[0] + 1)
        elif freshRange[0] <= previousRange[0] <= freshRange[1] <= previousRange[1]:
            totalRange -= (freshRange[1] - previousRange[0] + 1)
        elif freshRange[0] <= previousRange[0] and previousRange[1] <= freshRange[1]:
            totalRange -= (previousRange[1] - previousRange[0] + 1)
        elif previousRange[0] <= freshRange[0] and freshRange[1] <= previousRange[1]:
            totalRange -= (freshRange[1] - freshRange[0] + 1)

print(totalRange)
file = open("../../inputs/input-day5.txt", 'r')
# file = open("../../inputs/dummyInput-day5-2.txt", 'r')

inputData = file.read()
inputList = inputData.split("\n\n")

freshRangesString = inputList[0].split("\n")
freshRanges = [[] for i in range(len(freshRangesString))]
for (idFreshRange, freshRange) in enumerate(freshRangesString):
     rangeLimits = freshRange.split("-")
     freshRanges[idFreshRange] = [int(rangeLimits[0]), int(rangeLimits[1])]

# print(freshRanges)

totalRange = 0

for idFreshRange, freshRange in enumerate(freshRanges):
    for idPreviousRange, previousRange in enumerate(freshRanges[0:idFreshRange]):
        if previousRange[0] <= freshRange[0] <= previousRange[1] <= freshRange[1]:
            freshRange = [previousRange[0], freshRange[1]]
            freshRanges[idFreshRange] = [previousRange[0], freshRange[1]]
            freshRanges[idPreviousRange] = [-1, -1]
        elif freshRange[0] <= previousRange[0] <= freshRange[1] <= previousRange[1]:
            freshRange = [freshRange[0], previousRange[1]]
            freshRanges[idFreshRange] = [freshRange[0], previousRange[1]]
            freshRanges[idPreviousRange] = [-1, -1]
        elif freshRange[0] <= previousRange[0] and previousRange[1] <= freshRange[1]:
            freshRanges[idPreviousRange] = [-1, -1]
        elif previousRange[0] <= freshRange[0] and freshRange[1] <= previousRange[1]:
            freshRanges[idFreshRange] = [-1, -1]

freshRanges = [i for i in freshRanges if i != [-1, -1]]

totalRange = 0
for freshRange in freshRanges:
    totalRange += (freshRange[1] - freshRange[0] + 1)

print(totalRange)
# file = open("../../inputs/input-day5.txt", 'r')
file = open("../../inputs/dummyInput-day5.txt", 'r')

inputData = file.read()
inputList = inputData.split("\n\n")

freshRangesString = inputList[0].split("\n")
freshRanges = [[] for i in range(len(freshRangesString))]
for (idFreshRange, freshRange) in enumerate(freshRangesString):
     rangeLimits = freshRange.split("-")
     freshRanges[idFreshRange] = range(int(rangeLimits[0]), int(rangeLimits[1]) + 1)

maxRange = 0
for freshRange in freshRanges:
    if freshRange[-1] > maxRange:
        maxRange = freshRange[-1]

minRange = 100000000000000000000000
for freshRange in freshRanges:
    if freshRange[-1] < minRange:
        minRange = freshRange[0]

totalFresh = 0
for ingredient in range(minRange, maxRange + 1):
    isFresh = False
    for freshRange in freshRanges:
        if int(ingredient) in freshRange:
            isFresh = True
    if isFresh:
        totalFresh += 1

print(totalFresh)
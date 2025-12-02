file = open("../../inputs/input-day2.txt", 'r')
inputData = file.read()
inputList = inputData.split(",")

inputListList = [[] for i in range(len(inputList))]
for idEntry, entry in enumerate(inputList):
    inputListList[idEntry] = entry.split("-")

inputListListInt = [[] for i in range(len(inputListList))]
for idEntry, entry in enumerate(inputListList):
    inputListListInt[idEntry] = [int(entry[0]), int(entry[1])]

invalidIdSum = 0

for idEntry, entry in enumerate(inputListListInt):
    for number in range(inputListListInt[idEntry][0], inputListListInt[idEntry][-1]):
        numberString = str(number)
        if len(numberString) % 2 == 0:
            halfNumberLength = int(len(numberString)/2)
            if numberString[0:halfNumberLength] == numberString[halfNumberLength:]:
                invalidIdSum = invalidIdSum + number

print(invalidIdSum)
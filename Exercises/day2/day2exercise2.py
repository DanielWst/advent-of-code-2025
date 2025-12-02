file = open("../../inputs/input-day2.txt", 'r')
# file = open("../../inputs/dummyInput-day2.txt", 'r')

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
    for number in range(inputListListInt[idEntry][0], inputListListInt[idEntry][-1] + 1):
        numberString = str(number)

        for i in range(2,11):
            if len(numberString) % i == 0:
                partNumberLength = int(len(numberString) / i)

                isRepeating = True
                for j in range(0,i-1):
                    firstNumber = numberString[j * partNumberLength:(j+1) * partNumberLength]
                    secondNumber = numberString[(j+1) * partNumberLength:(j+2) * partNumberLength]
                    if firstNumber != secondNumber:
                        isRepeating = False
                if isRepeating:
                    invalidIdSum = invalidIdSum + number
                    break
                isRepeating = True

print(invalidIdSum)
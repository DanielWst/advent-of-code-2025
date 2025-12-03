file = open("../../inputs/input-day3.txt", 'r')
# file = open("../../inputs/dummyInput-day3-2.txt", 'r')

inputData = file.read()
inputList = inputData.split("\n")
# print(inputList)

totalJoltage = 0
for bank in inputList:
    indexHighestJoltage = -1
    concatHighestJoltage = ""
    for i in range(11, -1, -1):
        if i == 0:
            remainingBank = bank[indexHighestJoltage + 1:]
        else:
            remainingBank = bank[indexHighestJoltage + 1:-i]
        batteryHighestJoltage = max(remainingBank)
        indexHighestJoltage = remainingBank.index(batteryHighestJoltage) + indexHighestJoltage + 1
        concatHighestJoltage = str(concatHighestJoltage) + str(batteryHighestJoltage)
    totalJoltage = totalJoltage + int(concatHighestJoltage)

print(totalJoltage)
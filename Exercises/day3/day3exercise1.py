file = open("../../inputs/input-day3.txt", 'r')
# file = open("../../inputs/dummyInput-day3.txt", 'r')

inputData = file.read()
inputList = inputData.split("\n")
# print(inputList)

totalJoltage = 0
for bank in inputList:
    highestJoltage = 0
    for idBattery in range(0, len(bank) - 1):
        otherBatteries = bank[idBattery + 1:]
        for otherBattery in otherBatteries:
            currentJoltage = int(bank[idBattery] + otherBattery)
            if currentJoltage > highestJoltage:
                highestJoltage = currentJoltage
    totalJoltage = totalJoltage + highestJoltage
    highestJoltage = 0

print(totalJoltage)
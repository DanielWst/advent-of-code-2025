file = open("../../inputs/input-day3.txt", 'r')
# file = open("../../inputs/dummyInput-day3-2.txt", 'r')

inputData = file.read()
inputList = inputData.split("\n")
# print(inputList)

totalJoltage = 0
for bank in inputList:
    highestJoltage = 0
    for idFirstBattery in range(0, len(bank) - 11):
        secondBatteries = bank[idFirstBattery + 1:]
        for idSecondBattery in range(0, len(secondBatteries) - 10):
            thirdBatteries = secondBatteries[idSecondBattery + 1:]
            for idThirdBattery in range(0, len(thirdBatteries) - 9):
                fourthBatteries = thirdBatteries[idThirdBattery + 1:]
                for idFourthBattery in range(0, len(fourthBatteries) - 8):
                    fifthBatteries = fourthBatteries[idFourthBattery + 1:]
                    for idFifthBattery in range(0, len(fifthBatteries) - 7):
                        sixthBatteries = fifthBatteries[idFifthBattery + 1:]
                        for idSixthBattery in range(0, len(sixthBatteries) - 6):
                            seventhBatteries = sixthBatteries[idSixthBattery + 1:]
                            for idSeventhBattery in range(0, len(seventhBatteries) - 5):
                                eigthBatteries = seventhBatteries[idSeventhBattery + 1:]
                                for idEigthBattery in range(0, len(eigthBatteries) - 4):
                                    ninethBatteries = eigthBatteries[idEigthBattery + 1:]
                                    for idNinethBattery in range(0, len(ninethBatteries) - 3):
                                        tenthBatteries = ninethBatteries[idNinethBattery + 1:]
                                        for idTenthBattery in range(0, len(tenthBatteries) - 2):
                                            eleventhBatteries = tenthBatteries[idTenthBattery + 1:]
                                            for idEleventhBattery in range(0, len(eleventhBatteries) - 1):
                                                twelvethBatteries = eleventhBatteries[idEleventhBattery + 1:]
                                                for idTwelvethBattery in range(0, len(twelvethBatteries)):
                                                    currentJoltage = int(bank[idFirstBattery] + secondBatteries[idSecondBattery]
                                                                         + thirdBatteries[idThirdBattery] + fourthBatteries[idFourthBattery]
                                                                         + fifthBatteries[idFifthBattery] + sixthBatteries[idSixthBattery]
                                                                         + seventhBatteries[idSeventhBattery] + eigthBatteries[idEigthBattery]
                                                                         + ninethBatteries[idNinethBattery] + tenthBatteries[idTenthBattery]
                                                                         + eleventhBatteries[idEleventhBattery] + twelvethBatteries[idTwelvethBattery])
                                                    if currentJoltage > highestJoltage:
                                                        highestJoltage = currentJoltage

    totalJoltage = totalJoltage + highestJoltage
    highestJoltage = 0

print(totalJoltage)
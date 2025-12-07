file = open("../../inputs/input-day7.txt", 'r')
#file = open("../../inputs/dummyInput-day7.txt", 'r')

inputData = file.read()
inputListRows = inputData.split("\n")
#print(inputListRows)


# initialize matrix
inputMatrix = [[" " for i in range(max(len(row) for row in inputListRows))] for j in range(len(inputListRows))]

# Get matrix
for idRow, row in enumerate(inputListRows):
    for idCharacter, character in enumerate(row):
        inputMatrix[idRow][idCharacter] = character
#print(inputMatrix)

# Calculate
amtSplit = 0
for idRow, row in enumerate(inputMatrix[1:]):
    for idCharacter, character in enumerate(row):
        if inputMatrix[idRow-1][idCharacter] == "S" or inputMatrix[idRow-1][idCharacter] == "|":
            if inputMatrix[idRow][idCharacter] == ".":
                inputMatrix[idRow][idCharacter] = "|"
            elif inputMatrix[idRow][idCharacter] == ("^"):
                amtSplit += 1
                if idCharacter > 0:
                    inputMatrix[idRow][idCharacter-1] = "|"
                if idCharacter < len(row) - 1:
                    inputMatrix[idRow][idCharacter+1] = "|"

print(amtSplit)
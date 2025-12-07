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

# Change the S to a 1, representing 1 beam timeline
for idCharacter, character in enumerate(inputMatrix[0]):
    if character == "S":
        inputMatrix[0][idCharacter] = 1

# Calculate
for idRow in range(len(inputMatrix)):
    for idCharacter in range(len(inputMatrix[idRow])):
        if idRow == 0:
            continue
        if isinstance(inputMatrix[idRow-1][idCharacter], int):
            if inputMatrix[idRow][idCharacter] == ".":
                inputMatrix[idRow][idCharacter] = inputMatrix[idRow-1][idCharacter]
            elif isinstance(inputMatrix[idRow][idCharacter], int):
                inputMatrix[idRow][idCharacter] += inputMatrix[idRow-1][idCharacter]
            elif inputMatrix[idRow][idCharacter] == "^":
                if idCharacter > 0:
                    if inputMatrix[idRow][idCharacter-1] == ".":
                        inputMatrix[idRow][idCharacter-1] = inputMatrix[idRow-1][idCharacter]
                    elif isinstance(inputMatrix[idRow][idCharacter-1], int):
                        inputMatrix[idRow][idCharacter-1] += inputMatrix[idRow-1][idCharacter]
                if idCharacter < len(inputMatrix[idRow]) - 1:
                    if inputMatrix[idRow][idCharacter+1] == ".":
                        inputMatrix[idRow][idCharacter+1] = inputMatrix[idRow-1][idCharacter]
                    elif isinstance(inputMatrix[idRow][idCharacter+1], int):
                        inputMatrix[idRow][idCharacter+1] += inputMatrix[idRow-1][idCharacter]

amtTimelines = 0
for character in inputMatrix[-1]:
    if isinstance(character, int):
        amtTimelines += character

print(amtTimelines)
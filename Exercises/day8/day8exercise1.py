from math import sqrt

file = open("../../inputs/input-day8.txt", 'r')
#file = open("../../inputs/dummyInput-day8.txt", 'r')

MaxAmtConnections = 1000
#MaxAmtConnections = 10

inputData = file.read()
inputListRows = inputData.split("\n")
#print(inputListRows)

# initialize matrix
junctionBoxesString = [[" " for i in range(max(len(row) for row in inputListRows))] for j in range(len(inputListRows))]

# Get matrix
for idRow, row in enumerate(inputListRows):
    junctionBoxesString[idRow] = row.split(",")
#print(junctionBoxesString)

# Convert to floats
junctionBoxes = [[" " for i in range(max(len(row) for row in junctionBoxesString))] for j in range(len(junctionBoxesString))]
for idRow, row in enumerate(junctionBoxesString):
    for idNum, num in enumerate(row):
        junctionBoxes[idRow][idNum] = float(num)
#print(junctionBoxes)

# Calculate distances
distances = [[1000000 for i in range(len(junctionBoxes))] for j in range(len(junctionBoxes))]
for idJunctionBox, junctionBox in enumerate(junctionBoxes):
    for idOtherJunctionBox, otherJunctionBox in enumerate(junctionBoxes[:idJunctionBox]):
        distances[idJunctionBox][idOtherJunctionBox] = sqrt((pow(junctionBox[0] - otherJunctionBox[0], 2) + pow(junctionBox[1] - otherJunctionBox[1], 2) + pow(junctionBox[2] - otherJunctionBox[2], 2)))
#print(distances)


# Calculate which boxes are part of which circuits after connecting closest boxes n times
boxPartOfCircuit = [0 for i in range(len(junctionBoxes))]
circuitNr = 0
amtConnections = 0
while amtConnections < MaxAmtConnections:
    minDistance = min([min(element) for element in distances])
    for (idRow, row) in enumerate(distances):
        for (idDistance, distance) in enumerate(row[:idRow]):
            if distance == minDistance:
                if boxPartOfCircuit[idRow] == 0 and boxPartOfCircuit[idDistance] == 0:
                    circuitNr += 1
                    boxPartOfCircuit[idRow] = circuitNr
                    boxPartOfCircuit[idDistance] = circuitNr
                    amtConnections += 1
                elif boxPartOfCircuit[idRow] != 0 and boxPartOfCircuit[idDistance] != 0 and boxPartOfCircuit[idRow] != boxPartOfCircuit[idDistance]:
                    circuitToDisappear = boxPartOfCircuit[idDistance]
                    for idBox, box in enumerate(boxPartOfCircuit):                          # Merge the two circuits
                        if box == circuitToDisappear:
                            boxPartOfCircuit[idBox] = boxPartOfCircuit[idRow]
                    amtConnections += 1
                elif boxPartOfCircuit[idRow] != 0:
                    boxPartOfCircuit[idDistance] = boxPartOfCircuit[idRow]
                    amtConnections += 1
                elif boxPartOfCircuit[idDistance] != 0:
                    boxPartOfCircuit[idRow] = boxPartOfCircuit[idDistance]
                    amtConnections += 1
                distances[idRow][idDistance] = 1000000
    #print(boxPartOfCircuit)


circuitSizes = [0 for i in range(circuitNr)]
for i in range(circuitNr):
    for circuit in boxPartOfCircuit:
        if circuit == i + 1:
            circuitSizes[i] = circuitSizes[i] + 1
print(circuitSizes)

circuitSizes.sort()
print(circuitSizes)

print(circuitSizes[-1] * circuitSizes[-2] * circuitSizes[-3])
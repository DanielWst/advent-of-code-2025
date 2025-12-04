from matplotlib import pyplot

file = open("../../inputs/input-day4.txt", 'r')
# file = open("../../inputs/dummyInput-day4.txt", 'r')

inputData = file.read()
inputList = inputData.split("\n")

paperRolls = [[] for i in range(len(inputList))]
for idRow, row in enumerate(inputList):
    paperRolls[idRow] = list(row)
# print(paperRolls)

for row in paperRolls:
    for i in range(len(row)):
        if row[i] == "@":
            row[i] = 1
        else:
            row[i] = 0

for row in paperRolls:
    row.append(0)
    row.insert(0,0)

paperRolls.append([0]*len(paperRolls[0]))
paperRolls.insert(0, [0]*len(paperRolls[0]))

# print(paperRolls)

pyplot.matshow(paperRolls)
pyplot.show()

paperRollsRemoved = 1
totalRollsRemoved = 0
while paperRollsRemoved != 0:
    paperRollsRemoved = 0
    for i in range(len(paperRolls)):
        for j in range(len(paperRolls[i])):
            adjacentRolls = 0
            if paperRolls[i][j] == 1:
                if paperRolls[i-1][j-1] == 1:
                    adjacentRolls += 1
                if paperRolls[i][j-1] == 1:
                    adjacentRolls += 1
                if paperRolls[i+1][j-1] == 1:
                    adjacentRolls += 1
                if paperRolls[i-1][j+1] == 1:
                    adjacentRolls += 1
                if paperRolls[i][j+1] == 1:
                    adjacentRolls += 1
                if paperRolls[i+1][j+1] == 1:
                    adjacentRolls += 1
                if paperRolls[i-1][j] == 1:
                    adjacentRolls += 1
                if paperRolls[i+1][j] == 1:
                    adjacentRolls += 1

                if adjacentRolls < 4:
                    paperRolls[i][j] = 0
                    paperRollsRemoved += 1
                    totalRollsRemoved += 1

    pyplot.matshow(paperRolls)
    pyplot.show()

print(totalRollsRemoved)
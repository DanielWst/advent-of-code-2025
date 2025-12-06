import math

file = open("../../inputs/input-day6.txt", 'r')
# file = open("../../inputs/dummyInput-day6.txt", 'r')

inputData = file.read()
inputListRows = inputData.split("\n")

inputMatrix = [[] for i in range(len(inputListRows))]
for (idRow, row) in enumerate(inputListRows):
    inputMatrix[idRow] = row.split()

# transpose the matrix
transposedMatrix = [[0 for i in range(len(inputMatrix))] for j in range(len(inputMatrix[0]))]
for (idRow, row) in enumerate(inputMatrix):
    for (idCol, col) in enumerate(row):
        transposedMatrix[idCol][idRow] = inputMatrix[idRow][idCol]

# Get the math answers
subTotal = [[] for i in range(len(transposedMatrix))]
for (idRow, row) in enumerate(transposedMatrix):
    if row[-1] == '+':
        numbersToAdd = [[] for i in range(len(row) - 1)]
        for idNum, num in enumerate(row[:-1]):
            numbersToAdd[idNum] = int(num)
        subTotal[idRow] = sum(numbersToAdd)
    elif row[-1] == '*':
        numbersToMultiply = [[] for i in range(len(row) - 1)]
        for idNum, num in enumerate(row[:-1]):
            numbersToMultiply[idNum] = int(num)
        subTotal[idRow] = math.prod(numbersToMultiply)

grandTotal = sum(subTotal)
print(grandTotal)
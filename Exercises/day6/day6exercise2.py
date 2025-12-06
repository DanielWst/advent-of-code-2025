file = open("../../inputs/input-day6.txt", 'r')
# file = open("../../inputs/dummyInput-day6.txt", 'r')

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


# Transpose matrix
transposedMatrix = [["." for i in range(len(inputMatrix))] for j in range(len(inputMatrix[0]))]
for (idRow, row) in enumerate(inputMatrix):
    for (idCol, col) in enumerate(row):
        transposedMatrix[idCol][idRow] = inputMatrix[idRow][idCol]
#print(transposedMatrix)


# Get numbers from matrix
numbersWithSpaces = ["" for i in range(len(transposedMatrix))]
for (idRow, row) in enumerate(transposedMatrix):
    for (idNum, num) in enumerate(row[:-1]):
        numbersWithSpaces[idRow] = numbersWithSpaces[idRow] + num
#print(numbersWithSpaces)


# Remove spaces from numbers
numbers = ["" for i in range(len(numbersWithSpaces))]
for idNum, num in enumerate(numbersWithSpaces):
    numbers[idNum] = num.strip()
#print(numbers)


# Separate numbers by empty strings
separatedNumbersWithEmptyLists = [[] for j in range(len(numbers))]
index = 0
for (idNum, num) in enumerate(numbers):
    if num != "":
        separatedNumbersWithEmptyLists[index].append(num)
    else:
        index = index + 1
separatedNumbers = [i for i in separatedNumbersWithEmptyLists if i != []]
#print(separatedNumbers)


# Transform number entries to ints
separatedNumbersInt = [[] for i in range(len(separatedNumbers))]
for idNum, num in enumerate(separatedNumbers):
    separatedNumbersInt[idNum] = [0 for i in range(len(num))]

for idRow, row in enumerate(separatedNumbers):
    for idNum, num in enumerate(row):
        separatedNumbersInt[idRow][idNum] = int(num)
#print(separatedNumbersInt)


# Get operators from matrix
operatorsWithSpaces = ["+" for i in range(len(transposedMatrix))]
for (idRow, row) in enumerate(transposedMatrix):
    operatorsWithSpaces[idRow] = row[-1]
operators = [i for i in operatorsWithSpaces if i != " "]
#print(operators)


# Calculate
calculation = [0 for i in range(len(separatedNumbersInt))]
answers = [0 for i in range(len(separatedNumbersInt))]
for (idRow, row) in enumerate(separatedNumbersInt):
    if operators[idRow] == "+":
        answers[idRow] = 0
        for (idNum, num) in enumerate(row):
            answers[idRow] += num
    elif operators[idRow] == "*":
        answers[idRow] = 1
        for (idNum, num) in enumerate(row):
            answers[idRow] *= num
#print(answers)


grandTotal = sum(answers)
print(grandTotal)
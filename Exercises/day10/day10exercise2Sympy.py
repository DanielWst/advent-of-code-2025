import re
import numpy as np
from sympy import symbols, linsolve

file = open("../../inputs/input-day10.txt", 'r')
#file = open("../../inputs/dummyInput-day10.txt", 'r')
#file = open("../../inputs/dummyInput-day10-2.txt", 'r')

inputData = file.read()
inputListRows = inputData.split("\n")


# Get joltage levels
joltageList = [[] for i in range(len(inputListRows))]
for i in range(len(inputListRows)):
    joltageList[i] = inputListRows[i].split("{")[1].split("}")[0].split(",")
for i in range(len(joltageList)):
    for j in range(len(joltageList[i])):
        joltageList[i][j] = int(joltageList[i][j])
#print("Joltage levels: ", joltageList)

# Get joltage levels as numpy vectors
joltages = [np.array([]) for i in range(len(joltageList))]
for i in range(len(joltageList)):
    joltages[i] = np.array(joltageList[i])
#print("Joltage levels as vectors: ", joltages)


# Get buttons as strings
buttonString = ["" for j in range(len(inputListRows))]
for i in range(len(inputListRows)):
    buttonString[i] = re.search(r'\(.*\)', inputListRows[i]).group()
#print("Buttons as strings: ", buttonString)

# Get buttons as separate strings
buttonSeparateString = [[] for i in range(len(buttonString))]
for i in range(len(buttonString)):
    buttonSeparateString[i] = buttonString[i].split(" ")
#print("Buttons as separate strings: ", buttonSeparateString)

# Remove parentheses from buttons
buttonsWithoutParentheses = [[] for i in range(len(buttonSeparateString))]
for idButtonList, buttonList in enumerate(buttonSeparateString):
    for idButton, button in enumerate(buttonList):
        buttonsWithoutParentheses[idButtonList].append(re.sub('[()]', '', button))
#print("Buttons without parentheses: ", buttonsWithoutParentheses)

# Get buttons as separate numbers
buttonsSeparateNumbers = [[] for i in range(len(buttonsWithoutParentheses))]
for idButtonList, buttonList in enumerate(buttonsWithoutParentheses):
    for idButton, button in enumerate(buttonList):
        buttonsSeparateNumbers[idButtonList].append(button.split(","))
#print("Buttons as separate numbers: ", buttonsSeparateNumbers)

# Convert to integers
buttonsInt = [[] for i in range(len(buttonsSeparateNumbers))]
for idButtonList, buttonList in enumerate(buttonsSeparateNumbers):
    for idButton, button in enumerate(buttonList):
        buttonsInt[idButtonList].append([[] for i in range(len(button))])
        for idNum, num in enumerate(button):
            buttonsInt[idButtonList][idButton][idNum] = (int(num))
#print("Buttons: ", buttonsInt)

# Convert Buttons to list of lists of numpy vectors
buttons = [[np.array([]) for i in range(len(buttonsInt[j]))] for j in range(len(buttonsInt))]
for i in range(len(buttonsInt)):
    for j in range(len(buttonsInt[i])):
        buttons[i][j] = np.zeros(len(joltages[i]))
        for k in range(len(buttonsInt[i][j])):
            buttons[i][j][buttonsInt[i][j][k]] = 1
#print("Buttons as vectors: ", buttons)


# Get numpy matrices for button presses
presses = [np.array([]) for i in range(len(buttonsInt))]
for i in range(len(buttonsInt)):
    presses[i] = np.zeros((len(joltages[i]), len(buttonsInt[i])))
    for j in range(len(buttonsInt[i])):
        for k in range(len(joltages[i])):
            if k in buttonsInt[i][j]:
                presses[i][k][j] = 1
#for i in range(len(presses)):
#    print("Button presses as matrices", i, ":\n", presses[i])

# Calculate determinants of square matrices. The others are set to zero
determinants = [0 for i in range(len(presses))]
for i in range(len(presses)):
    if len(presses[i]) == len(presses[i][0]):
        determinants[i] = np.linalg.det(presses[i])
        #print("Determinant", i, ":", determinants[i])
#print("Determinants: ", determinants)


# Create Sympy equations from buttons and joltages
allVariables = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm']
variables = [[] for i in range(len(buttonsInt))]
equations = [[] for i in range(len(buttonsInt))]
for i in range(len(buttonsInt)):
    variables[i] = [allVariables[j] for j in range(len(buttonsInt[i]))]
    equations[i] = [str(joltages[i][j]) for j in range(len(joltages[i]))]      # Initialize equation with just joltages
    for j in range(len(joltages[i])):
        for k in range(len(buttonsInt[i])):
            if j in buttonsInt[i][k]:
                equations[i][j] = equations[i][j] + ' - ' + variables[i][k]
for i in range(len(equations)):
    print("Equation", i, ":", equations[i])

# Solve the sympy equations for each set
reducedEquations = [[] for i in range(len(equations))]
for i in range(len(equations)):
    reducedEquations[i] = linsolve(equations[i], symbols(variables[i])).args[0]
for i in range(len(reducedEquations)):
    print("Reduced equation", i, ":", reducedEquations[i])


# Calculate unknowns in each set of equations
nrUnknowns = [0 for i in range(len(reducedEquations))]
for i in range(len(reducedEquations)):
    testVariables = list(variables[i])
    for j in range(len(reducedEquations[i])):
        for k in range(len(testVariables)):
            if str(reducedEquations[i][j]).find(testVariables[k]) != -1:        # Check if variable in equation
                nrUnknowns[i] +=1
                testVariables[k] = 'x'      # Replace with variable that's never in equations, to avoid double counting
print("Unknowns in sets:", nrUnknowns)



# Calculate answers
answers = [1000 for i in range(len(buttonsInt))]
for i in range(len(reducedEquations)):
    if nrUnknowns[i] == 0:
        answers[i] = 0
        for j in range(len(reducedEquations[i])):
            answers[i] += int(reducedEquations[i][j])
        print("Answer", i, ":", answers[i])


    elif nrUnknowns[i] == 1:
        # Check which variable is in the equations
        variableInEquations = [False for j in range(len(variables[i]))]
        for n in range(len(variables[i])):
            for p in range(len(reducedEquations[i])):
                if str(reducedEquations[i][p]).find(variables[i][n]) != -1:        # Check if variable in equation
                    variableInEquations[n] = True

        #Get the variable as a symbol
        symbol = ''
        for n in range(len(variableInEquations)):
            if variableInEquations[n]:
                symbol = variables[i][n]

        # Calculate the possible answers for variable from 0 to x - 1
        x = 300
        possibleAnswers = [[1000 for i in range(len(reducedEquations[i]))] for j in range(x)]
        for n in range(len(possibleAnswers)):
            for p in range(len(possibleAnswers[n])):
                possibleAnswers[n][p] = reducedEquations[i][p].subs(symbol, n)

        # If button presses are negative or non-integer, change all presses to 1000 to not count it as lowest
        for n in range(len(possibleAnswers)):       # Loop over symbol
            for p in range(len(possibleAnswers[n])):        # Loop over each button
                if possibleAnswers[n][p] < 0 or possibleAnswers[n][p] % 1 != 0:
                    possibleAnswers[n] = [1000 for q in range(len(possibleAnswers[n]))]
                    break

        # Calculate sums of possible answers
        sumsOfPosAnswers = [sum(possibleAnswers[n]) for n in range(len(possibleAnswers))]

        # Calculate the lowest sum, and save it in the answers
        answers[i] = min(sumsOfPosAnswers)
        print("Answer", i, ":", answers[i])


    elif nrUnknowns[i] == 2:
        # Check which variables are in the equations
        variableInEquations = [False for j in range(len(variables[i]))]
        for n in range(len(variables[i])):
            for p in range(len(reducedEquations[i])):
                if str(reducedEquations[i][p]).find(variables[i][n]) != -1:        # Check if variable in equation
                    variableInEquations[n] = True

        #Get the variables as a list of symbols
        symbols = []
        for n in range(len(variableInEquations)):
            if variableInEquations[n]:
                symbols.append(variables[i][n])

        # Calculate the possible answers for variable from 0 to x - 1
        x = 300
        possibleAnswers = [[[1000 for i in range(len(reducedEquations[i]))] for j in range(x)] for k in range(x)]
        for n in range(len(possibleAnswers)):
            for p in range(len(possibleAnswers[n])):
                for q in range(len(possibleAnswers[n][p])):
                    possibleAnswers[n][p][q] = reducedEquations[i][q].subs(symbols[0], n).subs(symbols[1], p)

        # If button presses are negative or non-integer, change all presses to 1000 to not count it as lowest
        for n in range(len(possibleAnswers)):       # Loop over first symbol
            for p in range(len(possibleAnswers[n])):        # Loop over second symbol
                for q in range(len(possibleAnswers[n][p])):     # Loop over each button
                    if possibleAnswers[n][p][q] < 0 or possibleAnswers[n][p][q] % 1 != 0:
                        possibleAnswers[n][p] = [1000 for r in range(len(possibleAnswers[n][p]))]
                        break

        # Calculate sums of possible answers
        sumsOfPosAnswers = [[sum(possibleAnswers[n][p]) for p in range(len(possibleAnswers[n]))] for n in range(len(possibleAnswers))]

        # Calculate the lowest sum, and save it in the answers

        subMinimums = [0 for n in range(len(sumsOfPosAnswers))]
        for n in range(len(subMinimums)):
            subMinimums[n] = min(sumsOfPosAnswers[n])

        answers[i] = min(subMinimums)
        print("Answer", i, ":", answers[i])


    elif nrUnknowns[i] == 3:
        # Check which variables are in the equations
        variableInEquations = [False for j in range(len(variables[i]))]
        for n in range(len(variables[i])):
            for p in range(len(reducedEquations[i])):
                if str(reducedEquations[i][p]).find(variables[i][n]) != -1:        # Check if variable in equation
                    variableInEquations[n] = True

        #Get the variables as a list of symbols
        symbols = []
        for n in range(len(variableInEquations)):
            if variableInEquations[n]:
                symbols.append(variables[i][n])

        # Calculate the possible answers for variable from 0 to x - 1
        x = 130
        possibleAnswers = [[[[1000 for i in range(len(reducedEquations[i]))] for j in range(x)] for k in range(x)] for l in range(x)]
        for n in range(len(possibleAnswers)):
            for p in range(len(possibleAnswers[n])):
                for q in range(len(possibleAnswers[n][p])):
                    for r in range(len(possibleAnswers[n][p][q])):
                        possibleAnswers[n][p][q][r] = reducedEquations[i][r].subs(symbols[0], n).subs(symbols[1], p).subs(symbols[2], q)

        # If button presses are negative or non-integer, change all presses to 1000 to not count it as lowest
        for n in range(len(possibleAnswers)):       # Loop over first symbol
            for p in range(len(possibleAnswers[n])):        # Loop over second symbol
                for q in range(len(possibleAnswers[n][p])):     # Loop over third symbol
                    for r in range(len(possibleAnswers[n][p][q])):      # Loop over each button
                        if possibleAnswers[n][p][q][r] < 0 or possibleAnswers[n][p][q][r] % 1 != 0:
                            possibleAnswers[n][p][q] = [1000 for s in range(len(possibleAnswers[n][p][q]))]
                            break

        # Calculate sums of possible answers
        sumsOfPosAnswers = [[[sum(possibleAnswers[n][p][q]) for q in range(len(possibleAnswers[n][p]))] for p in range(len(possibleAnswers[n]))] for n in range(len(possibleAnswers))]

        # Calculate the lowest sum, and save it in the answers

        subSubMinimums = [[0 for q in range(len(sumsOfPosAnswers[n]))] for n in range(len(sumsOfPosAnswers))]
        for n in range(len(subSubMinimums)):
            for q in range(len(subSubMinimums[n])):
                subSubMinimums[n][q] = min(sumsOfPosAnswers[n][q])

        subMinimums = [0 for n in range(len(sumsOfPosAnswers))]
        for n in range(len(subMinimums)):
            subMinimums[n] = min(subSubMinimums[n])

        answers[i] = min(subMinimums)
        print("Answer", i, ":", answers[i])



print("Answers:", answers)


count = 0
for i in range(len(answers)):
    if answers[i] != 1000:
        count += 1
print("Total solved cases:", count)

print("All minimum number of buttons: ", answers)
print("Answer: ", sum(answers))
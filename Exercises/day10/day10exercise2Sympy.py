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
    reducedEquations[i] = linsolve(equations[i], symbols(variables[i]))
for i in range(len(reducedEquations)):
    print("Reduced equation", i, ":", reducedEquations[i])

# For set of equations without unknowns, calculate answer
answers = [1000 for i in range(len(buttonsInt))]
for i in range(len(reducedEquations)):
    hasUnknowns = False
    for j in range(len(reducedEquations[i].args[0])):
        for k in range(len(variables[i])):
            if variables[i][k] in str(reducedEquations[i].args[0][j]):
                hasUnknowns = True
    if not hasUnknowns:
        answers[i] = 0
        for j in range(len(reducedEquations[i].args[0])):
            answers[i] += int(reducedEquations[i].args[0][j])
print("Answers:", answers)


#print("All minimum number of buttons: ", minNumberButtons)
#print("Answer: ", sum(minNumberButtons))
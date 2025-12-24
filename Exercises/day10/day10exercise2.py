import itertools
import re
import numpy as np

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


# Calculate
minNumberButtons = [1000 for i in range(len(buttons))]
for i in range(len(buttons)):
    if determinants[i] != 0:
        print("Matrix", i, "is invertible, solving by inverse matrix.")
        inverseMatrix = np.linalg.inv(presses[i])
        answer = np.matmul(inverseMatrix, joltages[i])
        minNumberButtons[i] = round(sum(answer))
        print("Minimum number of buttons for", i, ": ", minNumberButtons[i])
    else:
        print("Matrix", i, "is not invertible, solving by brute force.")
        for j in range(np.max(joltages[i]), 1000):        # Try this many combinations. Start with maximum needed joltage value
            for k in itertools.combinations_with_replacement(buttons[i], j):     # Iterate over all combinations of buttons, multiple of the same buttons allowed
                currentJoltages = np.sum(k, 0)
                if all(currentJoltages == joltages[i]):
                    minNumberButtons[i] = j
                    print("Minimum number of buttons for", i, ": ", minNumberButtons[i])
                    break
            else:
                continue
            break

print("All minimum number of buttons: ", minNumberButtons)
print("Answer: ", sum(minNumberButtons))
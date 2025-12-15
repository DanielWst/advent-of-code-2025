import itertools
import re
import numpy as np

file = open("../../inputs/input-day10.txt", 'r')
#file = open("../../inputs/dummyInput-day10.txt", 'r')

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


# Calculate
minNumberButtons = [1000 for i in range(len(buttons))]
for i in range(len(buttons)):
    for j in range(1, 1000):        # Try this many combinations
        for k in itertools.combinations_with_replacement(buttons[i], j):     # Iterate over all combinations of buttons, multiple of the same buttons allowed
            currentJoltages = np.zeros(len(joltages[i]))
            for l in range(len(k)):         # Calculate the element-wise sum of all button vectors
                currentJoltages = np.add(currentJoltages, k[l])
            if all(currentJoltages == joltages[i]):
                minNumberButtons[i] = j
                print("Minimum number of buttons for ", i, ": ", minNumberButtons[i])
                break
        else:
            continue
        break

print("All minimum number of buttons: ", minNumberButtons)
print("Answer: ", sum(minNumberButtons))
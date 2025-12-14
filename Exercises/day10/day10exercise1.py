import itertools
import re
import numpy as np

file = open("../../inputs/input-day10.txt", 'r')
#file = open("../../inputs/dummyInput-day10.txt", 'r')

inputData = file.read()
inputListRows = inputData.split("\n")


# Get indicator lights as strings
lightString = ["" for i in range(len(inputListRows))]
for i in range(len(inputListRows)):
    lightString[i] = inputListRows[i].split("[")[1].split("]")[0]
#print("Indicator lights as strings: ", lightString)

# Get indicator lights as list of numpy vectors
lights = [np.array([]) for i in range(len(lightString))]
for i in range(len(lightString)):
    for j in range(len(lightString[i])):
        if lightString[i][j] == "#":
            lights[i] = np.append(lights[i], 1)
        elif lightString[i][j] == ".":
            lights[i] = np.append(lights[i], -1)
#print("Indicator lights: ", lights)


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

# Convert Buttons to list of lists numpy matrices
buttons = [[np.array([]) for i in range(len(buttonsInt[j]))] for j in range(len(buttonsInt))]
for i in range(len(buttonsInt)):
    for j in range(len(buttonsInt[i])):
        buttons[i][j] = np.identity(len(lights[i]))
        for k in range(len(buttonsInt[i][j])):
            buttons[i][j][buttonsInt[i][j][k]][buttonsInt[i][j][k]] = -1
#print("Buttons: ", buttons)


# Calculate
minNumberButtons = [len(buttons[i]) for i in range(len(buttons))]
for i in range(len(buttons)):
    for j in range(1, len(buttons[i])):        # Try this many combinations
        for k in itertools.combinations(buttons[i], j):     # Iterate over all combinations of buttons
            transformationMatrix = np.identity(len(lights[i]))
            for l in range(len(k)):         # Calculate the combined transformation matrix of this combination
                transformationMatrix = np.matmul(transformationMatrix, k[l])
            answer = np.matmul(transformationMatrix, np.ones(len(lights[i]))*-1)        # Start with all -1 (lights off)
            if all(answer == lights[i]):
                minNumberButtons[i] = j
                break
        else:
            continue
        break


print("All minimum amount of buttons: ", minNumberButtons)
print("Answer: ", sum(minNumberButtons))
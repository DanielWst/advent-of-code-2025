import re
import numpy as np

#file = open("../../inputs/input-day10.txt", 'r')
file = open("../../inputs/dummyInput-day10.txt", 'r')

inputData = file.read()
inputListRows = inputData.split("\n")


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
buttons = [[] for i in range(len(buttonsSeparateNumbers))]
for idButtonList, buttonList in enumerate(buttonsSeparateNumbers):
    for idButton, button in enumerate(buttonList):
        buttons[idButtonList].append([[] for i in range(len(button))])
        for idNum, num in enumerate(button):
            buttons[idButtonList][idButton][idNum] = (int(num))
print("Buttons: ", buttons)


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
print("Joltage levels as vectors: ", joltages)


# Get numpy matrices for button presses
presses = [np.array([]) for i in range(len(buttons))]
for i in range(len(buttons)):
    presses[i] = np.zeros((len(joltages[i]), len(buttons[i])))
    for j in range(len(buttons[i])):
        for k in range(len(joltages[i])):
            if k in buttons[i][j]:
                presses[i][k][j] = 1
for i in range(len(presses)):
    print("Button presses as matrices", i, ":\n", presses[i])
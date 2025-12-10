import re

#file = open("../../inputs/input-day10.txt", 'r')
file = open("../../inputs/dummyInput-day10.txt", 'r')

inputData = file.read()
inputListRows = inputData.split("\n")


# Get indicator lights as strings
lightString = ["" for i in range(len(inputListRows))]
for i in range(len(inputListRows)):
    lightString[i] = inputListRows[i].split("[")[1].split("]")[0]
#print("Indicator lights as strings: ", lightString)

# Get indicator lights as list of booleans
lights = [[] for i in range(len(lightString))]
for i in range(len(lightString)):
    for j in range(len(lightString[i])):
        if lightString[i][j] == "#":
            lights[i].append(True)
        elif lightString[i][j] == ".":
            lights[i].append(False)
print("Indicator lights: ", lights)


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
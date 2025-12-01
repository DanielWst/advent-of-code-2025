dialRange = range(99)
print(dialRange[5])

dial = 50
print(type(dial))

file = open("../../inputs/input-day1.txt", 'r')
inputData = file.read()
#print(inputData)

inputList = inputData.split("\n")

amtZero = 0

for idInputValue, inputValue in enumerate(inputList):
    if inputValue[0] == "R":
        move = inputValue.translate(str.maketrans('', '', 'R'))
        for i in range(int(move)):
            dial = dial + 1
            if dial % 100 == 0:
                amtZero += 1
    else:
        move = inputValue.translate(str.maketrans('', '', 'L'))
        for i in range(int(move)):
            dial = dial - 1
            if dial % 100 == 0:
                amtZero += 1

print(amtZero)
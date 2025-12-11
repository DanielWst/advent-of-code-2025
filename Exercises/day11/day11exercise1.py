import numpy as np

file = open("../../inputs/input-day11.txt", 'r')
#file = open("../../inputs/dummyInput-day11.txt", 'r')

inputData = file.read()
inputListRows = inputData.split("\n")

devicesList = []
for i in range(len(inputListRows)):
    devicesList.append(inputListRows[i].split(":")[0])
devicesList.append("out")
devices = np.array(devicesList)
print("Devices list: ", devicesList)
print("Devices: ", devices)

outputs = []
for i in range(len(inputListRows)):
    outputs.append(inputListRows[i].split(": ")[1].split(" "))
outputs.append([])      # Append empty array to represent no output flow from 'out'.
print("Outputs: ", outputs)

transformationMatrix = np.zeros((len(devicesList), len(devicesList)))
for i in range(len(outputs)):
    for j in range(len(outputs[i])):
        transformationMatrix[devicesList.index(outputs[i][j])][i] = 1
transformationMatrix[-1][-1] = 1        # Model 'out' going to 'out', so that we can add up several paths of different lengths
print("TransformationMatrix:\n", transformationMatrix)

amtPathsToOut = 0
oneDevice = np.zeros(len(devicesList))
oneDevice[devicesList.index("you")] = 1            # Vector representing only the device 'you'.
reachedDevices = oneDevice
for j in range(len(inputListRows)):     # Take the same number of steps as the amount of devices
    reachedDevices = np.matmul(transformationMatrix, reachedDevices)
amtPathsToOut = reachedDevices[-1]
print("Amount of paths to out: ", amtPathsToOut)
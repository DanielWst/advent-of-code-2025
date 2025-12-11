import numpy as np

#file = open("../../inputs/input-day11.txt", 'r')
file = open("../../inputs/dummyInput-day11-2.txt", 'r')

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


# Create transformation matrix to 'out'
transformToOut = np.zeros((len(devicesList), len(devicesList)))
for i in range(len(outputs)):
    for j in range(len(outputs[i])):
        transformToOut[devicesList.index(outputs[i][j])][i] = 1
transformToOut[-1][-1] = 1        # Model 'out' going to 'out', so that we can add up several paths of different lengths
#print("TransformationMatrix:\n", dacToFft)

# Create transformation matrix to 'dac'
transformToDac = np.array(transformToOut)
# Set flow from 'dac' to unitary so that flow stops there
for i in range(len(outputs)):
    transformToDac[i][devicesList.index("dac")] = 0
transformToDac[devicesList.index("dac")][devicesList.index("dac")] = 1
#print("TransformationMatrix:\n", svrToDac)

# Create transformation matrix to 'fft'
transformToFft = np.array(transformToOut)
# Set flow from 'fft' to unitary so that flow stops there
for i in range(len(outputs)):
    transformToFft[i][devicesList.index("fft")] = 0
transformToFft[devicesList.index("fft")][devicesList.index("fft")] = 1
#print("TransformationMatrix:\n", dacToFft)


# Amount of flows from 'svr' to 'dac':
svrToDac = 0
oneDevice = np.zeros(len(devicesList))
oneDevice[devicesList.index("svr")] = 1            # Vector representing only the device 'svr', the starting point.
reachedDevices = oneDevice
for j in range(len(inputListRows)):     # Take the same number of steps as the amount of devices
    reachedDevices = np.matmul(transformToDac, reachedDevices)
svrToDac = reachedDevices[-1]
print("Amount of paths from 'svr' to 'dac': ", svrToDac)

# Amount of flows from 'dac' to 'fft':
dacToFft = 0
oneDevice = np.zeros(len(devicesList))
oneDevice[devicesList.index("dac")] = 1            # Vector representing only the device 'dac', the starting point.
reachedDevices = oneDevice
for j in range(len(inputListRows)):     # Take the same number of steps as the amount of devices
    reachedDevices = np.matmul(transformToFft, reachedDevices)
dacToFft = reachedDevices[-1]
print("Amount of paths from 'dac' to 'fft': ", dacToFft)

# Amount of flows from 'fft' to 'out':
fftToOut = 0
oneDevice = np.zeros(len(devicesList))
oneDevice[devicesList.index("fft")] = 1            # Vector representing only the device 'fft', the starting point.
reachedDevices = oneDevice
for j in range(len(inputListRows)):     # Take the same number of steps as the amount of devices
    reachedDevices = np.matmul(transformToOut, reachedDevices)
fftToOut = reachedDevices[-1]
print("Amount of paths from 'fft' to 'out': ", fftToOut)

print("")


# Amount of flows from 'svr' to 'fft':
svrToFft = 0
oneDevice = np.zeros(len(devicesList))
oneDevice[devicesList.index("svr")] = 1            # Vector representing only the device 'svr', the starting point.
reachedDevices = oneDevice
for j in range(len(inputListRows)):     # Take the same number of steps as the amount of devices
    reachedDevices = np.matmul(transformToFft, reachedDevices)
svrToFft = reachedDevices[-1]
print("Amount of paths from 'svr' to 'fft': ", svrToFft)

# Amount of flows from 'fft' to 'dac':
fftToDac = 0
oneDevice = np.zeros(len(devicesList))
oneDevice[devicesList.index("fft")] = 1            # Vector representing only the device 'dac', the starting point.
reachedDevices = oneDevice
for j in range(len(inputListRows)):     # Take the same number of steps as the amount of devices
    reachedDevices = np.matmul(transformToDac, reachedDevices)
fftToDac = reachedDevices[-1]
print("Amount of paths from 'dac' to 'fft': ", fftToDac)

# Amount of flows from 'dac' to 'out':
dacToOut = 0
oneDevice = np.zeros(len(devicesList))
oneDevice[devicesList.index("dac")] = 1            # Vector representing only the device 'dac', the starting point.
reachedDevices = oneDevice
for j in range(len(inputListRows)):     # Take the same number of steps as the amount of devices
    reachedDevices = np.matmul(transformToOut, reachedDevices)
dacToOut = reachedDevices[-1]
print("Amount of paths from 'dac' to 'fft': ", dacToOut)

finalAnswer = svrToDac * dacToFft * fftToOut + svrToFft * fftToDac
print("Final answer: ", finalAnswer)
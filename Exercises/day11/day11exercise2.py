import numpy as np

file = open("../../inputs/input-day11.txt", 'r')
#file = open("../../inputs/dummyInput-day11-2.txt", 'r')

inputData = file.read()
inputListRows = inputData.split("\n")

devicesList = []
for i in range(len(inputListRows)):
    devicesList.append(inputListRows[i].split(":")[0])
devicesList.append("out")
devices = np.array(devicesList)
#print("Devices list: ", devicesList)
#print("Devices: ", devices)


# Create output array to 'out'.
# 'out' needs to point to 'out': flows stay there
outputs = []
for i in range(len(inputListRows)):
    outputs.append(inputListRows[i].split(": ")[1].split(" "))
outputs.append(["out"])      # Append array with just 'out', so that flows at 'out' stay there, and we can add up several paths of different lengths
#print("Outputs: ", outputs)


# Create output array from 'svr'.
# 'dac' needs to point to 'dac': flows stay there and does not flow through (Calculated elsewhere).
# 'fft' needs to point to 'fft': flows stay there and does not flow through (Calculated elsewhere).
outputsFromSvr = outputs.copy()
outputsFromSvr[devicesList.index("dac")] = ["dac"]
outputsFromSvr[devicesList.index("fft")] = ["fft"]
#print("Outputs from 'svr': ", outputsFromSvr)

# Create output array from 'dac'.
# 'fft' needs to point to 'fft': flows stay there and does not flow through (Calculated elsewhere).
outputsFromDac = outputs.copy()
outputsFromDac[devicesList.index("fft")] = ["fft"]
#print("Outputs from 'dac': ", outputsFromDac)

# Create output array from 'fft'.
# 'dac' needs to point to 'dac': flows stay there and does not flow through (Calculated elsewhere).
outputsFromFft = outputs.copy()
outputsFromFft[devicesList.index("dac")] = ["dac"]
#print("Outputs from 'fft': ", outputsFromFft)


# Create transformation matrix from 'svr'
transformFromSvr = np.zeros((len(devicesList), len(devicesList)))
for i in range(len(outputsFromSvr)):
    for j in range(len(outputsFromSvr[i])):
        transformFromSvr[devicesList.index(outputsFromSvr[i][j])][i] = 1
#print("Transformation matrix from 'svr':\n", transformFromSvr)

# Create transformation matrix from 'dac':
transformFromDac = np.zeros((len(devicesList), len(devicesList)))
for i in range(len(outputsFromDac)):
    for j in range(len(outputsFromDac[i])):
        transformFromDac[devicesList.index(outputsFromDac[i][j])][i] = 1
#print("Transformation matrix from 'dac':\n", transformFromDac)

# Create transformation matrix from 'fft':
transformFromFft = np.zeros((len(devicesList), len(devicesList)))
for i in range(len(outputsFromFft)):
    for j in range(len(outputsFromFft[i])):
        transformFromFft[devicesList.index(outputsFromFft[i][j])][i] = 1
#print("Transformation matrix from 'fft':\n", transformFromFft)


# Amount of flows directly from 'svr' to 'dac':
svrToDac = 0
startAtSvr = np.zeros(len(devicesList))
startAtSvr[devicesList.index("svr")] = 1            # Vector representing only the device 'svr', the starting point.
reachedDevicesSvrDac = startAtSvr
for j in range(len(inputListRows)):     # Take the same number of steps as the amount of devices
    reachedDevicesSvrDac = np.matmul(transformFromSvr, reachedDevicesSvrDac)
svrToDac = reachedDevicesSvrDac[devicesList.index("dac")]       # What reached 'dac'.
print("Amount of paths from 'svr' to 'dac': ", svrToDac)

# Amount of flows directly from 'dac' to 'fft':
dacToFft = 0
startAtDac = np.zeros(len(devicesList))
startAtDac[devicesList.index("dac")] = 1            # Vector representing only the device 'dac', the starting point.
reachedDevicesDacFft = startAtDac
for j in range(len(inputListRows)):     # Take the same number of steps as the amount of devices
    reachedDevicesDacFft = np.matmul(transformFromDac, reachedDevicesDacFft)
dacToFft = reachedDevicesDacFft[devicesList.index("fft")]       # What reached 'fft'.
print("Amount of paths from 'dac' to 'fft': ", dacToFft)

# Amount of flows directly from 'fft' to 'out':
fftToOut = 0
startAtFft = np.zeros(len(devicesList))
startAtFft[devicesList.index("fft")] = 1            # Vector representing only the device 'fft', the starting point.
reachedDevicesFftOut = startAtFft
for j in range(len(inputListRows)):     # Take the same number of steps as the amount of devices
    reachedDevicesFftOut = np.matmul(transformFromFft, reachedDevicesFftOut)
fftToOut = reachedDevicesFftOut[devicesList.index("out")]       # What reached 'out'.
print("Amount of paths from 'fft' to 'out': ", fftToOut)

print("")

# Amount of flows directly from 'svr' to 'fft':
svrToFft = 0
startAtSvr = np.zeros(len(devicesList))
startAtSvr[devicesList.index("svr")] = 1            # Vector representing only the device 'svr', the starting point.
reachedDevicesSvrFft = startAtSvr
for j in range(len(inputListRows)):     # Take the same number of steps as the amount of devices
    reachedDevicesSvrFft = np.matmul(transformFromSvr, reachedDevicesSvrFft)
svrToFft = reachedDevicesSvrFft[devicesList.index("fft")]       # What reached 'fft'.
print("Amount of paths from 'svr' to 'fft': ", svrToFft)

# Amount of flows directly from 'fft' to 'dac':
fftToDac = 0
startAtFft = np.zeros(len(devicesList))
startAtFft[devicesList.index("fft")] = 1            # Vector representing only the device 'fft', the starting point.
reachedDevicesFftDac = startAtFft
for j in range(len(inputListRows)):     # Take the same number of steps as the amount of devices
    reachedDevicesFftDac = np.matmul(transformFromFft, reachedDevicesFftDac)       # Same matrix as 'dac' to 'out'.
fftToDac = reachedDevicesFftDac[devicesList.index("dac")]       # What reached 'dac'.
print("Amount of paths from 'fft' to 'dac': ", fftToDac)

# Amount of flows directly from 'dac' to 'out':
dacToOut = 0
startAtDac = np.zeros(len(devicesList))
startAtDac[devicesList.index("dac")] = 1            # Vector representing only the device 'dac', the starting point.
reachedDevicesDacOut = startAtDac
for j in range(len(inputListRows)):     # Take the same number of steps as the amount of devices
    reachedDevicesDacOut = np.matmul(transformFromDac, reachedDevicesDacOut)
dacToOut = reachedDevicesDacOut[devicesList.index("out")]       # What reached 'out'.
print("Amount of paths from 'dac' to 'out': ", dacToOut)

print("")

finalAnswer = svrToDac * dacToFft * fftToOut + svrToFft * fftToDac * dacToOut
print("Final answer: ", finalAnswer)
from util import getAllFileLines, writeFileLines, FileLines

NEW_FILE_PREFIX = "extrusion"

START_RANGE = .8
END_RANGE = 1.2
NUM_STEPS = 40
BASE_EXTRUSION = 4.75058

fileLines: FileLines = getAllFileLines()

stepSize = len(fileLines.drawLines)//NUM_STEPS

outputLines = fileLines.startLines
totalRange = END_RANGE - START_RANGE
lastIndex = 0

# We stop a step before the actual end to give the last value time to appear
lastValue = len(fileLines.drawLines) - stepSize
for i in range(0, lastValue, stepSize):

	changeLines = fileLines.drawLines[lastIndex:i]
	lastIndex = i

	ratio = i/lastValue
	currentValue = (totalRange * ratio) + START_RANGE
	print(currentValue)

	actualValue = BASE_EXTRUSION * currentValue
	print(actualValue)

	outputLines += [line.replace(str(BASE_EXTRUSION), str(actualValue)) for line in changeLines]


outputLines += fileLines.drawLines[lastIndex:]

outputLines += fileLines.endLines

writeFileLines(outputLines, NEW_FILE_PREFIX)

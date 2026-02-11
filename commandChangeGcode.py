""" NOTE FOR EVALUATING RESULTS:

The sample will print from RIGHT to LEFT (from the viewer's standpoint)

That means the lower end of the range will be on the RIGHT

Be sure to label the sample BEFORE removing it from the build plate to ensure the directions don't get mixed up
"""

from util import getAllFileLines, writeFileLines, FileLines

NEW_FILE_PREFIX = "temp"

START_RANGE = 190
END_RANGE = 250
NUM_STEPS = 10
COMMAND = "M104 S<VAR>\n"

fileLines: FileLines = getAllFileLines()

stepSize = len(fileLines.drawLines)//NUM_STEPS

outputLines = fileLines.startLines
totalRange = END_RANGE - START_RANGE
lastIndex = 0
# We stop a step before the actual end to give the last value time to appear
lastValue = len(fileLines.drawLines) - stepSize
for i in range(0, lastValue, stepSize):

	outputLines += fileLines.drawLines[lastIndex:i]
	lastIndex = i

	ratio = i/lastValue
	currentValue = int(totalRange * ratio)
	print(currentValue)
	actualValue = START_RANGE + currentValue

	outputLines.append(COMMAND.replace("<VAR>", str(actualValue)))


outputLines += fileLines.drawLines[lastIndex:]

outputLines += fileLines.endLines

writeFileLines(outputLines, NEW_FILE_PREFIX)

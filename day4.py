with open('inputs/day4-barcodes.txt', 'r') as f:
    barcodes = [list(line.strip()) for line in f]

'''
# part 1 WIP

def generateInstructions(knownColors, instructionsLength):
    def build(instruction):
        if len(instruction) == instructionsLength:
            yield instruction
            return

        for color in knownColors:
            yield from build(instruction + [color])

    yield from build([])

def areInstructionsCorrect(originalBarcode, instruction):
    newBarcode = []
    originalBarcodeLength = len(originalBarcode)
    i = 0
    while len(newBarcode) < originalBarcodeLength:
        j = 0
        while j < len(instruction):
            if len(newBarcode) == originalBarcodeLength:
                break

            if (originalBarcode[i] != '?') and (originalBarcode[i] != instruction[j]):
                return False # the instructions are wrong if the colors don't match
            
            newBarcode.append(instruction[j])
            i+=1
            j+=1

    return True # the instructions create a valid barcode
'''

def doesInstructionWork(barcode, instructionsLength):
    instruction = ['?'] * instructionsLength
    
    for i, color in enumerate(barcode):
        if color == '?':
            continue

        # the instructions repeat throughout the barcode, and checking against '?' gives no validation.
        # so, we want to check against the colors we already have in the barcode to save time.
        # a given position in the original barcode should always be equal to this in the instructions:
        position = i % instructionsLength

        if instruction[position] == '?':
            instruction[position] = color
        elif instruction[position] != color:
            return None # if the colors don't match, we need a longer instruction to try a different repeat pattern
    
    return instruction

totalInstructionCount = 0
oneBarcodeToRuleThemAll = []
allOfTheColors = []

for barcode in barcodes:
    barcodeLength = len(barcode)
    knownColors = []

    i = 0
    while i < barcodeLength:
        if (barcode[i] != '?') and (barcode[i] not in knownColors):
            knownColors.append(barcode[i])
        if (barcode[i] != '?') and (barcode[i] not in allOfTheColors):
            allOfTheColors.append(barcode[i])
        oneBarcodeToRuleThemAll.append(barcode[i])
        i+=1

    instructionsLength = len(knownColors)
    if instructionsLength > 1:
        while instructionsLength <= barcodeLength:
            instruction = doesInstructionWork(barcode, instructionsLength)

            if instruction is not None:
                totalInstructionCount += len(instruction)
                break
            instructionsLength+=1
    else:
        totalInstructionCount += 1 # one color is good if we happen to have all '?' or just one color

print(totalInstructionCount)

# part 2

instructionsLength = len(allOfTheColors)
if instructionsLength > 1:
    while instructionsLength <= len(oneBarcodeToRuleThemAll):
        instruction = doesInstructionWork(oneBarcodeToRuleThemAll, instructionsLength)

        if instruction is not None:
            print(len(instruction))
            break
        instructionsLength+=1
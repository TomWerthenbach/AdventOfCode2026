from pathlib import Path
import math

input_path = Path(__file__).resolve().parent / "input.txt"
line = "".join(input_path.read_text(encoding="utf-8").splitlines())

def findLength(i):
    instruction = line[:i]
    for j in range(len(line)):
        instructionMultiplied = instruction * math.ceil(len(line)/i)
        if instructionMultiplied[j] == line[j] or line[j] == "?":
            continue
        elif instructionMultiplied[j] == "?":
            instructionList = list(instruction)
            instructionList[j%i] = line[j]
            instruction= ''.join(instructionList)
        else:
            return False
    return True

i = 1
while(not findLength(i)):
    i+= 1

print(i)   

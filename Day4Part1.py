from pathlib import Path
from itertools import product
import math

def findInstruction(i):
    letters = []
    for j in range(len(lines[i])):
        if lines[i][j] in letters or lines[i][j] == "?":
            continue
        else:
            letters.append(lines[i][j])
    if len(letters) == 0:
        return 1
    else:
        for k in range(len(letters), len(lines[i])+1):
            for comb in product(letters, repeat=k):
                instruction = ''.join(comb)
                instruction = instruction * math.ceil(len(lines[i]) / k)
                same = True
                for l in range(len(lines[i])):
                    if instruction[l] == lines[i][l] or lines[i][l] == "?":
                        continue
                    else:
                        same = False
                if same:
                    return k

input_path = Path(__file__).resolve().parent / "input.txt"
lines = input_path.read_text(encoding="utf-8").splitlines()

total = 0

for i in range(len(lines)):
    total += findInstruction(i)
        
print(total)
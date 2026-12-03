from pathlib import Path

input_path = Path(__file__).resolve().parent / "input.txt"
lines = input_path.read_text(encoding="utf-8").splitlines()

counter = 0

for i in range(len(lines)):
    for j in range (len(lines[0])):
        if lines[i][j] == ".":
            continue        
        for k in range(1, len(lines[0])):
            for l in range(k):
                try:
                    if (j + k -l < 0 or i + k - l <0 or j - l < 0 or j + k - l -l <0):
                        continue
                    if (lines[i + l][j + k -l] == "#" and lines[i + k - l ][j-l] == "#" and lines[i + k][j + k - l-l] == "#"):
                         counter += 1
                except:
                    pass
print(counter)
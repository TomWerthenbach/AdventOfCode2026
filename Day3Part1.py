from pathlib import Path

input_path = Path(__file__).resolve().parent / "input.txt"
lines = input_path.read_text(encoding="utf-8").splitlines()


counter = 0

for i in range(len(lines)):
    for j in range (len(lines[0])):
        if lines[i][j] == ".":
            continue
        if (len(lines) - i) <= (len(lines[0]) - j):
            end = len(lines) - i
        else:
            end = len(lines[0]) - j
        for k in range(1, end):
            if (lines[i][j + k] == "#" and lines[i + k][j] == "#" and lines[i + k][j + k] == "#"):
                counter += 1

print(counter)


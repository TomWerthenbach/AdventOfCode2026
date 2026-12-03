from pathlib import Path

basis_ordner = Path(__file__).resolve().parent
datei_pfad = basis_ordner / "input.txt"

data = {}
result = 1

with open(datei_pfad, "r", encoding="utf-8") as file:
    for line in file:
        if int(line) in data:
            data[int(line)] += 1
        else:
            data[int(line)] = 1

for i in range (3):
    result *= max(data, key = data.get)
    del data[max(data, key = data.get)]

print(result)

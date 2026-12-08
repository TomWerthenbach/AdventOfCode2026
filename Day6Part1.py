from pathlib import Path
input_path = Path(__file__).resolve().parent / "input.txt"
lines = input_path.read_text(encoding="utf-8").splitlines()

numbers = {}
for line in lines:
    firstLight, rest = line.split("-", 1)
    targets = rest.split(",")

    for t in targets:
        numbers.setdefault(firstLight, set()).add(t)
        numbers.setdefault(t, set()).add(firstLight)

def findMiddleRecursive(numbers):
    if len(numbers) == 1:
        return next(iter(numbers))
    else:
        lightsWithLessThanFourConnections = []
        for ele in numbers:
            if len(numbers[ele]) < 4:
                lightsWithLessThanFourConnections.append(ele)
            else:
                continue
        for ele in lightsWithLessThanFourConnections:
            del numbers[ele]
        for ele in numbers:
            for lightsWithLessThanFour in lightsWithLessThanFourConnections:
                 numbers[ele].discard(lightsWithLessThanFour)
        return(findMiddleRecursive(numbers))
    
print(findMiddleRecursive(numbers))           
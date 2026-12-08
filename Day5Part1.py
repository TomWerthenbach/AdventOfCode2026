from itertools import product
import math

numbers = []
total = 0

input = "[/3] [1->9] [oct] [*5] [2] [0->9] [3] [bksp] [*9]"
inputList = input.split()
for i in range(1, 4):
    for comb in product(inputList, repeat=i):
        value = 0
        for j in range(len(comb)):
            match comb[j]:
                case "[/3]":
                    value = math.floor(int(value) / 3)
                case "[1->9]":
                    value = str(value).replace("1", "9")
                case "[oct]":
                    value = str(oct(int(value)))[2:]
                case "[*5]":
                    value = int(value) * 5
                case "[2]":
                    value = str(value) + "2" if str(value) != "0" else 2
                case "[0->9]":
                    value = str(value).replace("0", "9")
                case "[3]":
                    value = str(value) + "3" if str(value) != "0" else 3
                case "[bksp]":
                    value = str(value)[:-1] if len(str(value)) >= 2 else 0
                case "[*9]":
                    value = int(value) * 9
                case _:
                    print("Fehler, Rechenoperation nicht gefunden")
        if int(value) in numbers:
            continue
        else:
            numbers.append(int(value))

for ele in numbers:
    total += int(ele)
print(total)
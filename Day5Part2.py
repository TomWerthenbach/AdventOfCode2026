from itertools import product
import math
import sys

sys.setrecursionlimit(100000)
def moreThanFourDigits(x, value):
    if len(str(x)) > 4:
        return int(value)
    else: 
        return int(x)

numberSet = {0}
newValues = {0}
total = 0

input = "[/3] [1->9] [oct] [*5] [2] [0->9] [3] [bksp] [*9]"
inputList = input.split()

newNumber = True
while(newNumber):
    newValue = set()
    for value in newValues:
        for operation in inputList:
            match operation:
                case "[/3]":
                    newValue.add(moreThanFourDigits(math.floor(int(value) / 3),value))
                case "[1->9]":
                    newValue.add(moreThanFourDigits(str(value).replace("1", "9"),value))
                case "[oct]":
                    newValue.add(moreThanFourDigits(str(oct(int(value)))[2:],value))
                case "[*5]":
                    newValue.add(moreThanFourDigits(int(value) * 5,value))
                case "[2]":
                    newValue.add(moreThanFourDigits(str(value) + "2" if str(value) != "0" else 2,value))
                case "[0->9]":
                    newValue.add(moreThanFourDigits(str(value).replace("0", "9"),value))
                case "[3]":
                    newValue.add(moreThanFourDigits(str(value) + "3" if str(value) != "0" else 3,value))
                case "[bksp]":
                    newValue.add(moreThanFourDigits(str(value)[:-1] if len(str(value)) >= 2 else 0,value))
                case "[*9]":
                    newValue.add(moreThanFourDigits(int(value) * 9,value))
                case _:
                    print("Fehler, Rechenoperation nicht gefunden")
    newValues = newValues.union(newValue)
    valuesToDelete = []
    for value in newValues:
        if value in numberSet:
            valuesToDelete.append(value)
    for value in valuesToDelete:
        newValues.remove(value)
    numberSet = numberSet.union(newValues)
    if len(newValues) == 0:
        newNumber = False
    print(newValues)

for ele in numberSet:
    total += int(ele)
print(total)
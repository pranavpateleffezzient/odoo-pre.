def counnt(inputlist):
    result = 0
    for i in inputlist:
        if type(i) == int:
            result += i
        else:
            result += counnt(i)
    return result

lista = [1, [2, [3, [4,5]],6,],7]
print("Total:", counnt(lista))

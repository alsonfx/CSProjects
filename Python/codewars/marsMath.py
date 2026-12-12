expression = "4^2+2/4-2*4+3"

# 1. convert expression into array
exprArray = [x for x in expression]
expr = ''
mergeIndex = []

for index, char in enumerate(exprArray):
    if char == '+':
        old = "".join(exprArray[index-1:index+2])
        new = '(' + "".join(exprArray[index-1:index+2]) +')'
        expression = expression.replace(old, new)
        mergeIndex.append(index)




print(expression)
print(mergeIndex)


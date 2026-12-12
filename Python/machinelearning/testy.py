def monkey_trouble(a, b):
    if (a and b) == True:
        return True
    if (a and b) == False:
        return False

print(monkey_trouble(True, True))
print(monkey_trouble(True, False))
print(monkey_trouble(False, True))
print(monkey_trouble(False, False))
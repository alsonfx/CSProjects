test = False
if test:
    xmas = open('xmas_test.txt', 'r')
    preamble = 5
else:
    xmas = open('xmas.txt', 'r')
    preamble = 25

ints = [int(line.strip()) for line in xmas]
xmas.close()

invalid = 0

for line in range(preamble, len(ints)):
    test_set = set(ints[line-preamble:line])
    test_num = ints[line]
    valid = False
    while test_set:
        difference = test_num - test_set.pop()
        if difference in test_set:
            valid = True
            break
    
    if valid is False:
        invalid = test_num
        print(f"The first invalid number is: {invalid}")
        break


answer = 0
for num1 in range(len(ints)):
    total = 0
    for num2 in range(num1, len(ints)):
        total += ints[num2]

        if total == invalid:
            list_ints = ints[num1:num2 + 1]
            answer = max(list_ints) + min(list_ints)
            break
    if answer != 0:
        break

print(f"The sum of the max and min of the contiguous set is: {answer}")
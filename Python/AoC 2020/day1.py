report = open('report.txt', 'r')

number = [int(line) for line in report]
part1 = 0
part2 = 0

for num1 in number:
    for num2 in number:
        if 2020 == num1 + num2:
            part1 = num1 * num2
        for num3 in number:
            if 2020 == num1 + num2 + num3:
                part2 = num1 * num2 * num3

print(f"the solution to part 1 is: {part1}")
print(f'The solution to part 2 is: {part2}')

report.close()
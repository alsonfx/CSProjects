code = open('code.txt', 'r')
code_list = [line.strip().split(' ') for line in code]
code_list = [(operation, int(num)) for operation, num in code_list]
code.close()


def execute(program):
    excuted = set()
    acc = 0
    code_line = 0
    while code_line < len(program):
        if code_line in excuted:
            # print(f"The acc when the code loops is: {acc}")
            # break
            return None
        excuted.add(code_line)
        operation, num = program[code_line]
        if operation == 'acc':
            acc += num
            code_line += 1
        elif operation == 'jmp':
            code_line += num
        else:
            code_line += 1
    return acc

for x in range(len(code_list)):
    swap = ''
    if code_list[x][0] == 'jmp':
        swap = 'nop'
    elif code_list[x][0] == 'nop':
        swap = 'jmp'
    else:
        continue

    new_code = code_list[:x] + [(swap, code_list[x][1])] + code_list[x+1:]
    executed_acc = execute(new_code)
    if executed_acc is not None:
        print(f"The acc of the corrected code is: {executed_acc}")
def validBraces(string):
    brace_pair = {'}': '{', ']': '[', ')': '('}
    open_brace = []
    for char in string:
        if char == '{' or char == '[' or char == '(':
            open_brace.append(char)

        if char == '}' or char == ']' or char == ')' and open_brace:
            if open_brace[-1] == brace_pair.get(char):
                open_brace.pop()

    if not open_brace:
        return True
    else:
        return False


def main():
    print(validBraces("()"))
    print(validBraces("[(])"))


if __name__ == '__main__':
    main()

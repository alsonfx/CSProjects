
def solve(s):
    counts = [ltr for ltr in s]
    cm = ''
    num = 0
    final = ''
    for ltr in counts:
        if cm == '':
            cm = ltr
            num = 1
        elif cm != ltr:
            if num == 1:
                final += cm
            else:
                final += str(num) + cm
            cm = ltr
            num = 1
        else:
            num += 1
    if num == 1:
        final += cm
    else:
        final += str(num) + cm
    print(final)

s = 'aaaabbbbzzdfaaaaaaaadddddffffffffffffffadddafffwwwweeeaaaffdddfzzzaaaa'
solve(s)

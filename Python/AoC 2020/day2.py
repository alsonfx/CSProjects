passwords = open('passwords.txt', 'r')

valid, valid2 = 0, 0

for line in passwords:
    limit, letter, password = line.split(' ')
    low, high = map(int, limit.split('-'))
    letter = letter[0]
    ps = password.rstrip()

    valid += (low <= ps.count(letter) <= high)

    valid2 += (ps[low-1] == letter) ^ (ps[high-1] == letter)


print(f"Part 1 valid passwords: {valid}")
print(f"Part 2 valid passwords: {valid2}")

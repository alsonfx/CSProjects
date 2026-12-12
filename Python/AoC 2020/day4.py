# determine if a passport is valid
# ensure each passport is a subset of the passports fields
# exclude the cid field
# count how many passwords are valid

import re

passports = open('passports.txt', 'r')

fields = {'byr', 'iyr', 'eyr', 'hgt', 'hcl', 'ecl', 'pid'}

valid, valid_data = 0, 0

for passport in passports.read().split('\n\n'):
    passport = dict(map(lambda x: x.split(':'), passport.split()))
    if fields.issubset(set(passport.keys())):
        data = True
        data = data and (1920 <= int(passport.get('byr')) <= 2002)
        data = data and (2010 <= int(passport.get('iyr')) <= 2020)
        data = data and (2020 <= int(passport.get('eyr')) <= 2030)

        cm_true = passport.get('hgt').endswith('cm') and (150 <= int(passport.get('hgt')[:-2]) <= 193)
        in_true = passport.get('hgt').endswith('in') and (59 <= int(passport.get('hgt')[:-2]) <= 76)

        data = data and (cm_true or in_true)

        data = data and bool(re.fullmatch(r'#[0-9a-f]{6}', passport.get('hcl')))
        data = data and bool(re.fullmatch(r'[0-9]{9}', passport.get('pid')))

        data = data and passport.get('ecl') in {'amb', 'blu', 'brn', 'gry', 'grn', 'hzl', 'oth'}

        valid += 1
        valid_data += data


print(f"Total Valid passports: {valid}")
print(f"Total Valid passports with good data: {valid_data}")

from collections import Counter

customs = open('customs.txt', 'r')

groups = customs.read().split('\n\n')
group_count = 0
all_yes_count = 0

for person in groups:
    questions = Counter(person)
    del questions['\n']
    group_count += (len(questions))

    all_yes = len(person.split())
    all_yes_count += sum(yes == all_yes for key, yes in questions.items())

print(f"The sum of the group responses is: {group_count}")
print(f"The total yesses per group is: {all_yes_count}")
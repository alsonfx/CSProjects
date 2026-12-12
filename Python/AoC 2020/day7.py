from collections import defaultdict

rules = open('rules.txt', 'r')

rules_list = []
count_list = []

for line in rules:
    parent_bag, child_bags = line.split(' bags contain ')
    if 'no other bags' in child_bags:
        rules_list.append((parent_bag, ''))
    else:
        child_bags = child_bags.split(', ')
        for child_bag in child_bags:
            rules_list.append((parent_bag, child_bag[2:(child_bag.index(' bag'))]))
            count_list.append((parent_bag, [int(child_bag[:1]), child_bag[2:(child_bag.index(' bag'))]]))
rules.close()

rules_dd = defaultdict(list)
for parent, child in rules_list:
    rules_dd[parent].append(child)

count_dd = defaultdict(list)
for parent, child in count_list:
    count_dd[parent].append(child)

def find_bag(dd, parent, target, path=[]):
    path = path + [parent]
    if parent == target:
        return path
    if parent not in dd:
        return None
    for new_parent in dd[parent]:
        if new_parent not in path:
            new_path = find_bag(dd, new_parent, target, path)
            if new_path:
                return new_path
    return None

paths = 0
for bag in rules_dd:
    bag_path = find_bag(rules_dd, bag, 'shiny gold')
    if bag_path:
        paths += 1

def count_bags(bag):
    if count_dd.get(bag):
        count = 1
        for num, child in count_dd.get(bag):
            count += num * count_bags(child)
        return count
    return 1


print(f"The total availables bags that can hold a shiny gold bag is: {paths - 1}")

print(f"The total bags needed for a shiny gold bag is: {count_bags('shiny gold') - 1}")
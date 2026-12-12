jolts = open('jolts.txt', 'r')
adapters = [int(line.strip()) for line in jolts]
jolts.close()

# sort the adapters
adapters.sort()

# add the port (0 jolts), add the device (+3 max adapter)
adapters = [0] + adapters + [adapters[-1] + 3]

# Track the current adapter in the list
# keep track of which are +1 and which are +3
curr, plus1, plus3 = 0, 0, 0

# cycle through the list and determine the setup
for adapter in adapters:
    if adapter - curr == 1:
        plus1 += 1
    if adapter - curr == 3:
        plus3 += 1
    curr = adapter

answer = plus1 * plus3
print(f"Total +1 adapters is: {plus1}")
print(f"Total +3 adapters is: {plus3}")
print(f"Answer is: {answer}")

# Set the default to input
# cycle through adapters, determine if they can be linked to previous
# adapter or port, if they can be, add a path
# add the sum of the paths to a list.
# return the max paths from our path list
paths = [1]

for start_adapter in range(1, len(adapters)):
    paths_for_current_adapter = 0
    for pathway in range(start_adapter):
        if adapters[pathway] + 3 >= adapters[start_adapter]:
            paths_for_current_adapter += paths[pathway]
    
    paths.append(paths_for_current_adapter)

print(f"The maximum number of paths is: {max(paths)}")
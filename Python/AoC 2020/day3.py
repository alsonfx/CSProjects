geo_map = open('map.txt', 'r')

# mark our position on the map
# keep track of x in the line
# keep track of y, which is the line number
# move x, y based on the slow given 3, 1
# If we encounter a tree "#" we count the trees

map_list = [line.rstrip() for line in geo_map]
geo_map.close()

slopes = [(1, 1), (3, 1), (5, 1), (7, 1), (1, 2)]
tree_product = 1

for x, y in slopes:
    xloc, yloc, trees = 0, 0, 0
    while True:
        yloc += y
        if yloc >= len(map_list):
            break
        xloc = (xloc + x) % len(map_list[xloc])
        if map_list[yloc][xloc] == "#":
            trees += 1

    tree_product *= trees
    print(f"Total number of trees encountered: {trees}")

print(f"The product of the total trees encountered: {tree_product}")

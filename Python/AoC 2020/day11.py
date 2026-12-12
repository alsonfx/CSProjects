from collections import Counter

# test dataset or not
test = False

if test:
    seating = open("seating_test.txt", 'r')
else:
    seating = open('seating.txt', 'r')


# parse the data into a list
layout = [list(line.strip()) for line in seating]
seating.close()


def cycle(grid):
    # create a blank grid
    new_grid = [['.' for position in row] for row in grid]

    # Loop the following
    # -> cycle through each seat
    for row_num, row in enumerate(grid):
        for pos_num, position in enumerate(row):

            # -> create a hash table (Counter) of the surroundings seats for each seat
            seat_grid = Counter(grid[row_num + x][pos_num + y] for x in range(-1, 2) for y in range(-1, 2)
                                if (x, y) != (0, 0)
                                and 0 <= row_num + x < len(grid)
                                and 0 <= pos_num + y < len(grid[row_num]))

            # -> apply our rules on each seat
            if position == "L" and seat_grid['#'] == 0:
                new_grid[row_num][pos_num] = "#"
            elif position == "#" and seat_grid['#'] >= 4:
                new_grid[row_num][pos_num] = "L"
            else:
                new_grid[row_num][pos_num] = grid[row_num][pos_num]
    
    # count the number of occupied seats
    taken_seats = 0
    for row in new_grid:
        taken_seats += row.count('#')
    return taken_seats, new_grid

# compare occupied seats with original occupied seats
seats1, first_layout = 0, layout
seats2, second_layout = cycle(first_layout)
while True:
    if seats1 == seats2:
        print(f"The seats stabilize at: {seats2}")
        break
    seats1, first_layout = seats2, second_layout
    seats2, second_layout = cycle(first_layout)


def cycle2(grid):
    # create a blank grid
    new_grid = [['.' for position in row] for row in grid]

    # create a variable that is the length of the rows and positions
    rows, positions = len(grid), len(grid[0])

    # Loop the following
    # -> cycle through each seat
    for row_num, row in enumerate(grid):
        for pos_num, position in enumerate(row):

            # -> scanning the seats in each direction until we encount another seat
            occupied = 0

            # Up and left = -1, -1
            # Up = 0, -1 etc..
            # range(-1, 2), range(-1, 2)
            for x in range(-1, 2):
                for y in range(-1, 2):
                    if (x, y) == (0, 0):
                        continue

                    row_x = row_num + x
                    pos_y = pos_num + y

                    while 0 <= row_x < rows and 0 <= pos_y < positions and grid[row_x][pos_y] == '.':
                        row_x += x
                        pos_y += y

                    if 0 <= row_x < rows and 0 <= pos_y < positions:
                        occupied += (grid[row_x][pos_y] == '#')


            # -> apply our rules on each seat
            if position == "L" and occupied == 0:
                new_grid[row_num][pos_num] = "#"
            elif position == "#" and occupied >= 5:
                new_grid[row_num][pos_num] = "L"
            else:
                new_grid[row_num][pos_num] = grid[row_num][pos_num]
    
    # count the number of occupied seats
    taken_seats = 0
    for row in new_grid:
        taken_seats += row.count('#')
    return taken_seats, new_grid


# compare occupied seats with original occupied seats
seats1, first_layout = 0, layout
seats2, second_layout = cycle2(first_layout)
while True:
    if seats1 == seats2:
        print(f"The seats stabilize at: {seats2}")
        break
    seats1, first_layout = seats2, second_layout
    seats2, second_layout = cycle2(first_layout)
# find the midpoint of the row, keep top or bottom based on F or B
# find the midpoint of the column, keep top or bottom based on L or R
# determine seat ID and keep track of largest ID

zones = open('zones.txt', 'r')
max_id = 0
seats = []

for line in zones:
    rows = [*range(128)]
    columns = [*range(8)]

    for letter in line:
        if letter == 'F':
            midrow = len(rows) // 2
            rows = rows[:midrow]
        elif letter == 'B':
            midrow = len(rows) // 2
            rows = rows[midrow:]
        elif letter == 'L':
            midcol = len(columns) // 2
            columns = columns[:midcol]
        elif letter == 'R':
            midcol = len(columns) // 2
            columns = columns[midcol:]

    seat_id = rows[0] * 8 + columns[0]
    if seat_id > max_id:
        max_id = seat_id
    seats.append(seat_id)

zones.close()

myseat = 0
seats.sort()
for x in range(len(seats) - 1):
    if seats[x + 1] - seats[x] != 1:
        myseat = seats[x] + 1
        break


print(f"Largest seat ID is: {max_id}")
print(f"My seat on the plane is: {myseat}")

# FILE = "./sample.txt"
FILE = "./input.txt"

with open(FILE) as f:

    lines = f.readlines()

    SIZE = len(lines[0].rstrip())
    GRID = [[0] * SIZE for _ in range(SIZE)]

    for i, line in enumerate(lines):
        for j, char in enumerate(line.rstrip()):
            if char == "#":
                GRID[i][j] = 1


# check if we have a square
def check_square(top_left, top_right):

    dist_x = top_right[1] - top_left[1]
    dist_y = top_right[0] - top_left[0]

    # otherwise python will wrap around negative indices
    if top_left[1] - dist_y < 0:
        return 0

    # trying new way to handle out of bounds
    # using error handling? Ain't no way!
    try:
        bottom_left = GRID[top_left[0] + dist_x][top_left[1] - dist_y]
        bottom_right = GRID[top_right[0] + dist_x][top_right[1] - dist_y]

    except IndexError:
        return 0

    return bottom_left and bottom_right


res = 0
for i in range(SIZE - 1):  # top left can't exist in the last row
    for j in range(SIZE - 1): # or col

        if not GRID[i][j]:
            continue

        # possible square
        top_left = (i, j)

        # this now needs to check a subset of the grid
        # not just the row
        for x in range(i, SIZE - 1):  # top right can't be in the last row
            for y in range(j + 1, SIZE):  # only check right of top left

                if not GRID[x][y]:
                    continue

                top_right = (x, y)

                res += check_square(top_left, top_right)

print(res)

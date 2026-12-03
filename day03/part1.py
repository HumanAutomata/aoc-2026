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
    side = top_right[1] - top_left[1]

    # square would hit out of bounds
    if top_left[0] + side >= SIZE:
        return 0

    bottom_left = GRID[top_right[0] + side][top_right[1]]
    bottom_right = GRID[top_left[0] + side][top_left[1]]

    return bottom_left and bottom_right


res = 0
for i in range(SIZE - 1):  # top left can't exist in the last row or col
    for j in range(SIZE - 1):

        if not GRID[i][j]:
            continue

        # possible square
        top_left = (i, j)

        for index in range(j + 1, SIZE):

            if not GRID[i][index]:
                continue

            top_right = (i, index)
            res += check_square(top_left, top_right)


print(res)

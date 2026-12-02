"""
02/12/26
"""

from enum import Enum

# FILE = "./sample.txt"
FILE = "./input.txt"

PATTERN = "roygbv"


class Pattern(Enum):
    R = 0
    O = 1
    Y = 2
    G = 3
    B = 4
    V = 5


def main():

    with open(FILE, encoding="utf-8") as file:
        instructions = file.read().rstrip().upper()

    res = 0

    # start at r
    curr_waypoint = "R"

    for waypoint in instructions:

        # going the same waypoint
        if waypoint == curr_waypoint:
            res += len(PATTERN)
            continue

        curr_index = Pattern[curr_waypoint].value
        new_index = Pattern[waypoint].value

        # going forward in the pattern
        if new_index > curr_index:
            res += new_index - curr_index
        # need to wrap around (go do next pattern)
        else:
            res += new_index + len(PATTERN) - curr_index

        curr_waypoint = waypoint

    print(res)


if __name__ == "__main__":
    main()

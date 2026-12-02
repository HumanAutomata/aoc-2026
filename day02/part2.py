"""
02/12/26
"""

# Greedy approach
# max distance is going to the next identical waypoint
# pick max distance between waypoints

from collections import defaultdict

# FILE = "./sample.txt"
FILE = "./input.txt"

PATTERN = "ROYGBV"

# max dist approach:
# R -> V -> B -> G -> Y -> O
# you to same R -> R
# or one index lower R -> O
# and if O doesn't exist you keep going back by one index (Y)


def main():

    with open(FILE, encoding="utf-8") as file:
        instructions = file.read().rstrip().upper()

    freq = defaultdict(int)

    for waypoint in instructions:
        freq[waypoint] += 1

    # moving to first R
    res = 6

    waypoints = list(freq.keys())

    # doing the r jumps first
    char = "R"

    while waypoints:
        # R -> R
        res += len(PATTERN) * (freq[char] - 1)
        waypoints.remove(char)

        # we traversed the last waypoint type
        if not waypoints:
            break

        # add extra move to the next, different waypoint
        res += len(PATTERN) - 1

        # choose the char before
        char = PATTERN[PATTERN.index(char) - 1]

        # find next available char
        while char not in waypoints:
            char = PATTERN[PATTERN.index(char) - 1]
            res -= 1

    print(res)


if __name__ == "__main__":
    main()

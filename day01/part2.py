"""
02/12/26
"""

from collections import defaultdict

# FILE = "./sample.txt"
FILE = "./input.txt"


def main():

    with open(FILE, encoding="utf-8") as file:
        lines = [line.rstrip() for line in file]

    freq = defaultdict(int)

    for item in lines:
        freq[item] += 1

    sorted_freq = sorted(freq.items(), key=lambda x: x[1], reverse=False)

    num_of_items = 3
    res = 1

    for item, _ in sorted_freq:

        if num_of_items == 0:
            break

        res *= int(item)
        num_of_items -= 1

    print(res)


if __name__ == "__main__":
    main()

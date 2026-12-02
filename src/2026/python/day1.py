from collections import Counter
from functools import reduce

from helper import test


def part1(input: str) -> int:
    # lines = [l.replace('\n', '') for l in input]
    # print(lines)
    c = Counter(input)
    mc = [int(id) for id, _ in c.most_common(3)]
    # print(mc)
    prod = reduce(lambda x, y: x * y, mc)
    return prod


def part2(input: str) -> int:
    # lines = [l.replace('\n', '') for l in input]
    # print(lines)
    c = Counter(input)
    n = len(c)
    lc = [int(id) for id, _ in c.most_common()[n - 3:]]
    # print(lc)
    prod = reduce(lambda x, y: x * y, lc)
    return prod


if __name__ == '__main__':
    input = None

    with open(f'src/2026/resources/day1/real.txt', 'r') as file:
        input = [l.replace('\n', '') for l in file.readlines()]

    print(f'part 1: {test([(input, 20065374)], part1)}')
    print(f'part 2: {test([(input, 226130328)], part2)}')
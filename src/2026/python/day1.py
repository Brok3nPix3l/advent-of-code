from collections import Counter
from functools import reduce

from helper import test, read_file, TestCase


def part1(input: str) -> int:
    c = Counter(input.split('\n'))
    mc = [int(id) for id, _ in c.most_common(3)]
    # print(mc)
    prod = reduce(lambda x, y: x * y, mc)
    return prod


def part2(input: str) -> int:
    c = Counter(input.split('\n'))
    n = len(c)
    lc = [int(id) for id, _ in c.most_common()[n - 3:]]
    # print(lc)
    prod = reduce(lambda x, y: x * y, lc)
    return prod


if __name__ == '__main__':
    sample_input = read_file('src/2026/resources/day1-sample.txt')
    real_input = read_file('src/2026/resources/day1-real.txt')
    
    
    print(f'part 1: {test([
        TestCase(sample_input, 186276, 'sample'),
        TestCase(real_input, 20065374, 'real')
        ], part1)}')

    
    print(f'part 2: {test([
        TestCase(sample_input, 193050, 'sample'),
        TestCase(real_input, 226130328, 'real')
        ], part2)}')
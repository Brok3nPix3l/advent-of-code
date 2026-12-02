from collections import Counter
from functools import reduce


def part1(file: str) -> int:
    with open(f'src/2026/resources/day1/{file}', 'r') as input:
        lines = [l.replace('\n', '') for l in input.readlines()]
        # print(lines)
        c = Counter(lines)
        mc = [int(id) for id, _ in c.most_common(3)]
        # print(mc)
        prod = reduce(lambda x, y: x * y, mc)
        return prod


def part2(file: str) -> int:
    with open(f'src/2026/resources/day1/{file}', 'r') as input:
        lines = [l.replace('\n', '') for l in input.readlines()]
        # print(lines)
        c = Counter(lines)
        n = len(c)
        lc = [int(id) for id, _ in c.most_common()[n - 3:]]
        # print(lc)
        prod = reduce(lambda x, y: x * y, lc)
        return prod


if __name__ == '__main__':
    expected = 20065374
    res = part1('real.txt')
    print(f'part 1: {'passed' if res == expected else f'failed; got {res} expected {expected}'}')
    
    expected = 226130328
    res = part2('real.txt')
    print(f'part 2: {'passed' if res == expected else f'failed; got {res} expected {expected}'}')
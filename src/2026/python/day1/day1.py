from collections import Counter
from functools import reduce

def part1(file: str) -> str:
    with open(f'src/2026/python/day1/{file}', 'r') as input:
        lines = [l.replace('\n', '') for l in input.readlines()]
        # print(lines)
        c = Counter(lines)
        mc = [int(id) for id, _ in c.most_common(3)]
        # print(mc)
        prod = reduce(lambda x, y: x * y, mc)
        return str(prod)


def part2(file: str) -> str:
    with open(f'src/2026/python/day1/{file}', 'r') as input:
        lines = [l.replace('\n', '') for l in input.readlines()]
        # print(lines)
        c = Counter(lines)
        n = len(c)
        lc = [int(id) for id, _ in c.most_common()[n - 3:]]
        # print(lc)
        prod = reduce(lambda x, y: x * y, lc)
        return str(prod)


if __name__ == '__main__':
    print(f'part1: {part1('real.txt')}')
    print(f'part2: {part2('real.txt')}')
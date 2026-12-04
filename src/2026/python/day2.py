from collections import defaultdict
from collections import Counter

from helper import test, read_file, TestCase


COLORS = 'roygbv'

def construct_next_color_distances_dict():
    next_color_distances = defaultdict(dict)
    
    for i, c in enumerate(COLORS):
        for j in range(i + 1, i + 7):
            c2 = COLORS[j % len(COLORS)]
            # print(f'{c} -> {c2} in {j - i} steps')
            next_color_distances[c][c2] = j - i

    return next_color_distances

NEXT_COLOR_DISTANCES = construct_next_color_distances_dict()


def part1(program: str) -> int:
    steps = 0
    
    for c in program:
        steps += NEXT_COLOR_DISTANCES[COLORS[steps % len(COLORS)]][c]

    return steps


def part2(program: str) -> int:
    steps = 0
    counter = Counter(program)

    optimized_program = ''
    for c in 'r' + COLORS[:0:-1]:
        if c not in counter:
            continue

        steps += NEXT_COLOR_DISTANCES[COLORS[steps % len(COLORS)]][c] + 6 * (counter[c] - 1)
        optimized_program += c * counter[c]
    
    
    # print(optimized_program)
    return steps


if __name__ == '__main__':
    real_input = read_file('src/2026/resources/day2-real.txt')
    
    print(f'part 1: {test([
        TestCase('obbvb', 16),
        TestCase('roygbv', 11),
        TestCase('vbgyor', 30),
        TestCase('vvvvvv', 35),
        TestCase(real_input, 3397, 'real')
        ], part1)}')


    print(f'part 2: {test([
        TestCase('rybryb', 32),
        TestCase('vrvbvg', 33),
        TestCase('groovyyoyo', 55),
        TestCase('roygbvroygbvroygbv', 103),
        TestCase(real_input, 5515, 'real')
        ], part2)}')
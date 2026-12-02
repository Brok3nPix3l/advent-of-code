from collections import defaultdict
from collections import Counter

from helper import test


COLORS = 'roygbv'


def part1(program: str) -> str:
    steps = 0
    
    for c in program:
        steps += 1
        # print(f'c={c}')
        cur_color = COLORS[steps % len(COLORS)]
        # print(f'cur_color={cur_color} steps={steps}')
        while cur_color != c:
            steps += 1
            cur_color = COLORS[steps % len(COLORS)]
            # print(f'cur_color={cur_color} steps={steps}')

    return steps


def part2(program: str) -> str:
    steps = 0

    next_color_distances = defaultdict(dict)

    for i, c in enumerate(COLORS):
        for j in range(i + 1, i + 7):
            c2 = COLORS[j % len(COLORS)]
            # print(f'{c} -> {c2} in {j - i} steps')
            next_color_distances[c][c2] = j - i

    # print(next_color_distances)
    
    counter = Counter(program)

    optimized_program = ''
    for c in 'r' + COLORS[:0:-1]:
        if c not in counter:
            continue

        steps += next_color_distances[COLORS[steps % len(COLORS)]][c] + 6 * (counter[c] - 1)
        optimized_program += c * counter[c]
    
    
    # print(optimized_program)
    return steps


if __name__ == '__main__':
    input = None
    
    with open('src/2026/resources/day2/real.txt', 'r') as buf:
        input = buf.read()

    print(f'part 1: {test([
        ('obbvb', 16),
        ('roygbv', 11),
        ('vbgyor', 30),
        ('vvvvvv', 35),
        (input, 3397)
        ], part1)}')


    print(f'part 2: {test([
        ('rybryb', 32),
        ('vrvbvg', 33),
        ('groovyyoyo', 55),
        ('roygbvroygbvroygbv', 103),
        (input, 5515)
        ], part2)}')
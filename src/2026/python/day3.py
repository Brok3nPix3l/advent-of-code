from helper import test, read_file, TestCase


def part1(input: str) -> int:
    rows = input.split('\n')
    # print(rows)
    WIDTH = len(rows)
    LENGTH = len(rows[0])
    squares = 0
    
    for y, row in enumerate(rows):
        for x, cell in enumerate(row):
            # print(cell)
            if cell != '#':
                continue
             
            # print(f'x={x} y={y}')
            for offset in range(1, min(LENGTH - y, WIDTH - x)):
                # print(f'offset={offset}')
                if rows[y + offset][x] == '#' and rows[y][x + offset] == '#' and rows[y + offset][x + offset] == '#':
                    squares += 1

    return squares


def part2(input: str) -> int:
    rows = input.split('\n')
    # print(rows)
    WIDTH = len(rows)
    LENGTH = len(rows[0])
    squares = set()
    
    for y, row in enumerate(rows):
        for x, cell in enumerate(row):
            # print(cell)
            if cell != '#':
                continue
             
            # print(f'x={x} y={y}')
            for x2 in range(x + 1, WIDTH):
                if rows[y][x2] == '#':
                    # print(f'x2={x2} y={y}')
                    offset = x2 - x
                    if bounds_safe_lookup(y + offset, x, rows) == '#' and bounds_safe_lookup(y + offset, x + offset, rows) == '#':
                        squares.add(tuple(sorted([(x, y), (x2, y), (y + offset, x), (y + offset, x + offset)])))

            for y2 in range(y + 1, LENGTH):
                for x2 in range(x + 1, WIDTH):
                    if rows[y2][x2] == '#':
                        # print(f'x2={x2} y2={y2}')
                        dx = x2 - x
                        dy = y2 - y

                        if bounds_safe_lookup(y2 + dx, x2 - dy, rows) == '#' and bounds_safe_lookup(y + dx, x - dy, rows) == '#':
                            squares.add(tuple(sorted([(x, y), (x2, y2), (y2 + dx, x2 - dy), (y2 + dx, x - dy)])))

    return len(squares)


def bounds_safe_lookup(y: int, x: int, l: list[str]) -> str | None:
    if 0 <= y < len(l) and 0 <= x < len(l[y]):
        return l[y][x]

    return None


if __name__ == '__main__':
    sample_inputs = [read_file(f'src/2026/resources/day3-sample-{i}.txt') for i in range(16)]
    real_input = read_file('src/2026/resources/day3-real.txt')


    print(f'part 1: {test([
        TestCase(sample_inputs[0], 1, 'sample 0'),
        TestCase(sample_inputs[1], 1, 'sample 1'),
        TestCase(sample_inputs[2], 1, 'sample 2'),
        TestCase(sample_inputs[3], 1, 'sample 3'),
        TestCase(sample_inputs[4], 2, 'sample 4'),
        TestCase(sample_inputs[5], 2, 'sample 5'),
        TestCase(sample_inputs[6], 2, 'sample 6'),
        TestCase(sample_inputs[7], 2, 'sample 7'),
        TestCase(sample_inputs[8], 5, 'sample 8'),
        TestCase(sample_inputs[9], 30, 'sample 9'),
        TestCase(real_input, 279, 'real')
        ], part1)}')
    
    
    print(f'part 2: {test([
        TestCase(sample_inputs[0], 1, 'sample 0'),
        TestCase(sample_inputs[10], 1, 'sample 10'),
        TestCase(sample_inputs[11], 1, 'sample 11'),
        TestCase(sample_inputs[12], 1, 'sample 12'),
        TestCase(sample_inputs[13], 6, 'sample 13'),
        TestCase(sample_inputs[14], 6, 'sample 14'),
        TestCase(sample_inputs[3], 5, 'sample 3'),
        TestCase(sample_inputs[15], 196, 'sample 15'),
        TestCase(real_input, 1110, 'real')
        ], part2)}')
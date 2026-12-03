from helper import test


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
    input = None
    
    with open('src/2026/resources/day3/real.txt', 'r') as buf:
        input = buf.read()

    print(f'part 1: {test([
        ("""#...#
.....
.....
.....
#...#""", 1),
        (""".#..#
.....
.....
.#..#
.....""", 1),
        (""".....
.....
.##..
.##..
.....""", 1),
        ("""#.###
.##.#
##.##
.#.#.
.##.#""", 1),
        ("""#..#
.##.
.##.
#..#""", 2),
        ("""#...#
.....
..#.#
.....
#.#.#""", 2),
        ("""#...#..
.......
..#...#
.......
#...#..
.......
..#...#""", 2),
        (""".##..
.##.#
.....
#.##.
..##.""", 2),
        ("""#.#.#
.....
#.#.#
.....
#.#.#""", 5),
        ("""#####
#####
#####
#####
#####""", 30),
        (input, 279)
        ], part1)}')
    
    
    print(f'part 2: {test([
        ("""#...#
.....
.....
.....
#...#""", 1),
        (""".#...
....#
.....
#....
...#.""", 1),
        ("""..#..
.....
#...#
.....
..#..""", 1),
        ("""....#..
.......
#......
.......
......#
.......
..#....""", 1),
        ("""#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""", 6),
        ("""..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""", 6),
        ("""#.###
.##.#
##.##
.#.#.
.##.#""", 5),
        ("""#######
#######
#######
#######
#######
#######
#######""", 196),
        (input, 1110)
        ], part2)}')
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
    squares = 0
    
    for y, row in enumerate(rows):
        for x, cell in enumerate(row):
            # print(cell)
            if cell != '#':
                continue
             
            # print(f'x={x} y={y}')
            for x2 in range(x + 1, WIDTH):
                if rows[y][x2] == '#':
                    offset = x2 - x
                    if rows[y][x + offset] == '#' and rows[y + offset][x] == '#' and rows[y + offset][x + offset] == '#':
                        squares += 1

            for y2 in range(y + 1, LENGTH):
                for x2 in range(WIDTH):
                    if rows[y2][x2] == '#':
                        dx = x2 - x
                        dy = y2 - y

                        if rows[y2 + dx][x2 - dy] == '#' and rows[y2 + dx][x - dy] == '#':
                            squares += 1

    return squares


if __name__ == '__main__':
#     input = None
    
#     with open('src/2026/resources/day3/real.txt', 'r') as buf:
#         input = buf.read()

#     print(f'part 1: {test([
#         ("""#...#
# .....
# .....
# .....
# #...#""", 1),
#         (""".#..#
# .....
# .....
# .#..#
# .....""", 1),
#         (""".....
# .....
# .##..
# .##..
# .....""", 1),
#         ("""#.###
# .##.#
# ##.##
# .#.#.
# .##.#""", 1),
#         ("""#..#
# .##.
# .##.
# #..#""", 2),
#         ("""#...#
# .....
# ..#.#
# .....
# #.#.#""", 2),
#         ("""#...#..
# .......
# ..#...#
# .......
# #...#..
# .......
# ..#...#""", 2),
#         (""".##..
# .##.#
# .....
# #.##.
# ..##.""", 2),
#         ("""#.#.#
# .....
# #.#.#
# .....
# #.#.#""", 5),
#         ("""#####
# #####
# #####
# #####
# #####""", 30),
#         (input, 279)
#         ], part1)}')
    
    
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
        # (input, )
        ], part2)}')
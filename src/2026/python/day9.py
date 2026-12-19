from enum import Enum

from helper import read_file, test, TestCase


def part1(mainboard: str) -> int:
    lines = mainboard.split('\n')
    n = len(lines)

    possible_connections = [[{
        Direction.UP: True,
        Direction.DOWN: True,
        Direction.RIGHT: True,
        Direction.LEFT: True,
        } for _ in range(n)] for _ in range(n)]
    required_connections = [[{
        Direction.UP: False,
        Direction.DOWN: False,
        Direction.RIGHT: False,
        Direction.LEFT: False,
        } for _ in range(n)] for _ in range(n)]
    BASE_PRINTING_TIMES = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
    }

    for y, line in enumerate(lines):
        for x, trace in enumerate(line):
            if y == 0:
                possible_connections[y][x][Direction.UP] = False
            
            if x == 0:
                possible_connections[y][x][Direction.LEFT] = False
            
            if y == n - 1:
                possible_connections[y][x][Direction.DOWN] = False
            
            if x == n - 1:
                possible_connections[y][x][Direction.RIGHT] = False

            
            match trace:
                case '#':
                    if y > 0:
                        possible_connections[y - 1][x][Direction.DOWN] = False
                    
                    if x > 0:
                        possible_connections[y][x - 1][Direction.RIGHT] = False
                    
                    if y < n - 1:
                        possible_connections[y + 1][x][Direction.UP] = False
                    
                    if x < n - 1:
                        possible_connections[y][x + 1][Direction.LEFT] = False
                case '|':
                    if x > 0:
                        possible_connections[y][x - 1][Direction.RIGHT] = False
                    
                    if x < n - 1:
                        possible_connections[y][x + 1][Direction.LEFT] = False

                    if y > 0:
                        required_connections[y - 1][x][Direction.DOWN] = True
                    
                    if y < n - 1:
                        required_connections[y + 1][x][Direction.UP] = True
                case '-':
                    if y > 0:
                        possible_connections[y - 1][x][Direction.DOWN] = False
                    
                    if y < n - 1:
                        possible_connections[y + 1][x][Direction.UP] = False

                    if x > 0:
                        required_connections[y][x - 1][Direction.RIGHT] = True
                    
                    if x < n - 1:
                        required_connections[y][x + 1][Direction.LEFT] = True
                case 'F':
                    if y > 0:
                        possible_connections[y - 1][x][Direction.DOWN] = False
                    
                    if x > 0:
                        possible_connections[y][x - 1][Direction.RIGHT] = False

                    if y < n - 1:
                        required_connections[y + 1][x][Direction.UP] = True
                    
                    if x < n - 1:
                        required_connections[y][x + 1][Direction.LEFT] = True
                case '7':
                    if x < n - 1:
                        possible_connections[y][x + 1][Direction.LEFT] = False
                    
                    if y > 0:
                        possible_connections[y - 1][x][Direction.DOWN] = False

                    if x > 0:
                        required_connections[y][x - 1][Direction.RIGHT] = True
                    
                    if y < n - 1:
                        required_connections[y + 1][x][Direction.UP] = True
                case 'L':
                    if y < n - 1:
                        possible_connections[y + 1][x][Direction.UP] = False
                    
                    if x > 0:
                        possible_connections[y][x - 1][Direction.RIGHT] = False

                    if y > 0:
                        required_connections[y - 1][x][Direction.DOWN] = True
                    
                    if x < n - 1:
                        required_connections[y][x + 1][Direction.LEFT] = True
                case 'J':
                    if y < n - 1:
                        possible_connections[y + 1][x][Direction.UP] = False
                    
                    if x < n - 1:
                        possible_connections[y][x + 1][Direction.LEFT] = False

                    if y > 0:
                        required_connections[y - 1][x][Direction.DOWN] = True
                    
                    if x > 0:
                        required_connections[y][x - 1][Direction.RIGHT] = True

    modified_a_trace = True
    while modified_a_trace:
        modified_a_trace = False
        for y, line in enumerate(lines):
            new_line = ''
            for x, trace in enumerate(line):
                if trace != '.':
                    new_line += trace
                    continue

                if (not possible_connections[y][x][Direction.LEFT] and not possible_connections[y][x][Direction.RIGHT]
                    or required_connections[y][x][Direction.DOWN] and required_connections[y][x][Direction.UP]):
                    new_line += '|'

                    
                    if x > 0:
                        possible_connections[y][x - 1][Direction.RIGHT] = False
                    
                    if x < n - 1:
                        possible_connections[y][x + 1][Direction.LEFT] = False

                    if y > 0:
                        required_connections[y - 1][x][Direction.DOWN] = True
                    
                    if y < n - 1:
                        required_connections[y + 1][x][Direction.UP] = True

                    
                    modified_a_trace = True
                elif (not possible_connections[y][x][Direction.UP] and not possible_connections[y][x][Direction.DOWN]
                      or required_connections[y][x][Direction.RIGHT] and required_connections[y][x][Direction.LEFT]):
                    new_line += '-'

                    
                    if y > 0:
                        possible_connections[y - 1][x][Direction.DOWN] = False
                    
                    if y < n - 1:
                        possible_connections[y + 1][x][Direction.UP] = False

                    if x > 0:
                        required_connections[y][x - 1][Direction.RIGHT] = True
                    
                    if x < n - 1:
                        required_connections[y][x + 1][Direction.LEFT] = True

                    
                    modified_a_trace = True
                elif (not possible_connections[y][x][Direction.UP] and not possible_connections[y][x][Direction.LEFT]
                      or required_connections[y][x][Direction.RIGHT] and required_connections[y][x][Direction.DOWN]):
                    new_line += 'F'


                    if y > 0:
                        possible_connections[y - 1][x][Direction.DOWN] = False
                    
                    if x > 0:
                        possible_connections[y][x - 1][Direction.RIGHT] = False

                    if y < n - 1:
                        required_connections[y + 1][x][Direction.UP] = True
                    
                    if x < n - 1:
                        required_connections[y][x + 1][Direction.LEFT] = True


                    modified_a_trace = True
                elif (not possible_connections[y][x][Direction.UP] and not possible_connections[y][x][Direction.RIGHT]
                      or required_connections[y][x][Direction.LEFT] and required_connections[y][x][Direction.DOWN]):
                    new_line += '7'


                    if x < n - 1:
                        possible_connections[y][x + 1][Direction.LEFT] = False
                    
                    if y > 0:
                        possible_connections[y - 1][x][Direction.DOWN] = False

                    if x > 0:
                        required_connections[y][x - 1][Direction.RIGHT] = True
                    
                    if y < n - 1:
                        required_connections[y + 1][x][Direction.UP] = True


                    modified_a_trace = True
                elif (not possible_connections[y][x][Direction.LEFT] and not possible_connections[y][x][Direction.DOWN]
                      or required_connections[y][x][Direction.UP] and required_connections[y][x][Direction.RIGHT]):
                    new_line += 'L'


                    if y < n - 1:
                        possible_connections[y + 1][x][Direction.UP] = False
                    
                    if x > 0:
                        possible_connections[y][x - 1][Direction.RIGHT] = False

                    if y > 0:
                        required_connections[y - 1][x][Direction.DOWN] = True
                    
                    if x < n - 1:
                        required_connections[y][x + 1][Direction.LEFT] = True


                    modified_a_trace = True
                elif (not possible_connections[y][x][Direction.RIGHT] and not possible_connections[y][x][Direction.DOWN]
                      or required_connections[y][x][Direction.UP] and required_connections[y][x][Direction.LEFT]):
                    new_line += 'J'


                    if y < n - 1:
                        possible_connections[y + 1][x][Direction.UP] = False
                    
                    if x < n - 1:
                        possible_connections[y][x + 1][Direction.LEFT] = False

                    if y > 0:
                        required_connections[y - 1][x][Direction.DOWN] = True
                    
                    if x > 0:
                        required_connections[y][x - 1][Direction.RIGHT] = True


                    modified_a_trace = True
                else:
                    new_line += trace

            lines[y] = new_line

    print_time = 0
    for y, line in enumerate(lines):
        for x, trace in enumerate(line):
            if trace not in BASE_PRINTING_TIMES:
                continue
            print_time += BASE_PRINTING_TIMES[trace] * (1 + y + 1000 * x) 

    return print_time


def part2(mainboard: str) -> int:
    lines = mainboard.split('\n')
    n = len(lines)

    possible_connections = [[{
        Direction.UP: True,
        Direction.DOWN: True,
        Direction.RIGHT: True,
        Direction.LEFT: True,
        } for _ in range(n)] for _ in range(n)]
    required_connections = [[{
        Direction.UP: False,
        Direction.DOWN: False,
        Direction.RIGHT: False,
        Direction.LEFT: False,
        } for _ in range(n)] for _ in range(n)]
    BASE_PRINTING_TIMES = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
    }

    for y, line in enumerate(lines):
        for x, trace in enumerate(line):
            if y == 0:
                possible_connections[y][x][Direction.UP] = False
            
            if x == 0:
                possible_connections[y][x][Direction.LEFT] = False
            
            if y == n - 1:
                possible_connections[y][x][Direction.DOWN] = False
            
            if x == n - 1:
                possible_connections[y][x][Direction.RIGHT] = False

            
            match trace:
                case '#':
                    if y > 0:
                        possible_connections[y - 1][x][Direction.DOWN] = False
                    
                    if x > 0:
                        possible_connections[y][x - 1][Direction.RIGHT] = False
                    
                    if y < n - 1:
                        possible_connections[y + 1][x][Direction.UP] = False
                    
                    if x < n - 1:
                        possible_connections[y][x + 1][Direction.LEFT] = False
                case '|':
                    if x > 0:
                        possible_connections[y][x - 1][Direction.RIGHT] = False
                    
                    if x < n - 1:
                        possible_connections[y][x + 1][Direction.LEFT] = False

                    if y > 0:
                        required_connections[y - 1][x][Direction.DOWN] = True
                    
                    if y < n - 1:
                        required_connections[y + 1][x][Direction.UP] = True
                case '-':
                    if y > 0:
                        possible_connections[y - 1][x][Direction.DOWN] = False
                    
                    if y < n - 1:
                        possible_connections[y + 1][x][Direction.UP] = False

                    if x > 0:
                        required_connections[y][x - 1][Direction.RIGHT] = True
                    
                    if x < n - 1:
                        required_connections[y][x + 1][Direction.LEFT] = True
                case 'F':
                    if y > 0:
                        possible_connections[y - 1][x][Direction.DOWN] = False
                    
                    if x > 0:
                        possible_connections[y][x - 1][Direction.RIGHT] = False

                    if y < n - 1:
                        required_connections[y + 1][x][Direction.UP] = True
                    
                    if x < n - 1:
                        required_connections[y][x + 1][Direction.LEFT] = True
                case '7':
                    if x < n - 1:
                        possible_connections[y][x + 1][Direction.LEFT] = False
                    
                    if y > 0:
                        possible_connections[y - 1][x][Direction.DOWN] = False

                    if x > 0:
                        required_connections[y][x - 1][Direction.RIGHT] = True
                    
                    if y < n - 1:
                        required_connections[y + 1][x][Direction.UP] = True
                case 'L':
                    if y < n - 1:
                        possible_connections[y + 1][x][Direction.UP] = False
                    
                    if x > 0:
                        possible_connections[y][x - 1][Direction.RIGHT] = False

                    if y > 0:
                        required_connections[y - 1][x][Direction.DOWN] = True
                    
                    if x < n - 1:
                        required_connections[y][x + 1][Direction.LEFT] = True
                case 'J':
                    if y < n - 1:
                        possible_connections[y + 1][x][Direction.UP] = False
                    
                    if x < n - 1:
                        possible_connections[y][x + 1][Direction.LEFT] = False

                    if y > 0:
                        required_connections[y - 1][x][Direction.DOWN] = True
                    
                    if x > 0:
                        required_connections[y][x - 1][Direction.RIGHT] = True

    modified_a_trace = True
    while modified_a_trace:
        modified_a_trace = False
        for y, line in enumerate(lines):
            new_line = ''
            for x, trace in enumerate(line):
                if trace != '.':
                    new_line += trace
                    continue

                if (not possible_connections[y][x][Direction.LEFT] and not possible_connections[y][x][Direction.RIGHT]
                    or required_connections[y][x][Direction.DOWN] and required_connections[y][x][Direction.UP]):
                    new_line += '|'

                    
                    if x > 0:
                        possible_connections[y][x - 1][Direction.RIGHT] = False
                    
                    if x < n - 1:
                        possible_connections[y][x + 1][Direction.LEFT] = False

                    if y > 0:
                        required_connections[y - 1][x][Direction.DOWN] = True
                    
                    if y < n - 1:
                        required_connections[y + 1][x][Direction.UP] = True

                    
                    modified_a_trace = True
                elif (not possible_connections[y][x][Direction.UP] and not possible_connections[y][x][Direction.DOWN]
                      or required_connections[y][x][Direction.RIGHT] and required_connections[y][x][Direction.LEFT]):
                    new_line += '-'

                    
                    if y > 0:
                        possible_connections[y - 1][x][Direction.DOWN] = False
                    
                    if y < n - 1:
                        possible_connections[y + 1][x][Direction.UP] = False

                    if x > 0:
                        required_connections[y][x - 1][Direction.RIGHT] = True
                    
                    if x < n - 1:
                        required_connections[y][x + 1][Direction.LEFT] = True

                    
                    modified_a_trace = True
                elif (not possible_connections[y][x][Direction.UP] and not possible_connections[y][x][Direction.LEFT]
                      or required_connections[y][x][Direction.RIGHT] and required_connections[y][x][Direction.DOWN]):
                    new_line += 'F'


                    if y > 0:
                        possible_connections[y - 1][x][Direction.DOWN] = False
                    
                    if x > 0:
                        possible_connections[y][x - 1][Direction.RIGHT] = False

                    if y < n - 1:
                        required_connections[y + 1][x][Direction.UP] = True
                    
                    if x < n - 1:
                        required_connections[y][x + 1][Direction.LEFT] = True


                    modified_a_trace = True
                elif (not possible_connections[y][x][Direction.UP] and not possible_connections[y][x][Direction.RIGHT]
                      or required_connections[y][x][Direction.LEFT] and required_connections[y][x][Direction.DOWN]):
                    new_line += '7'


                    if x < n - 1:
                        possible_connections[y][x + 1][Direction.LEFT] = False
                    
                    if y > 0:
                        possible_connections[y - 1][x][Direction.DOWN] = False

                    if x > 0:
                        required_connections[y][x - 1][Direction.RIGHT] = True
                    
                    if y < n - 1:
                        required_connections[y + 1][x][Direction.UP] = True


                    modified_a_trace = True
                elif (not possible_connections[y][x][Direction.LEFT] and not possible_connections[y][x][Direction.DOWN]
                      or required_connections[y][x][Direction.UP] and required_connections[y][x][Direction.RIGHT]):
                    new_line += 'L'


                    if y < n - 1:
                        possible_connections[y + 1][x][Direction.UP] = False
                    
                    if x > 0:
                        possible_connections[y][x - 1][Direction.RIGHT] = False

                    if y > 0:
                        required_connections[y - 1][x][Direction.DOWN] = True
                    
                    if x < n - 1:
                        required_connections[y][x + 1][Direction.LEFT] = True


                    modified_a_trace = True
                elif (not possible_connections[y][x][Direction.RIGHT] and not possible_connections[y][x][Direction.DOWN]
                      or required_connections[y][x][Direction.UP] and required_connections[y][x][Direction.LEFT]):
                    new_line += 'J'


                    if y < n - 1:
                        possible_connections[y + 1][x][Direction.UP] = False
                    
                    if x < n - 1:
                        possible_connections[y][x + 1][Direction.LEFT] = False

                    if y > 0:
                        required_connections[y - 1][x][Direction.DOWN] = True
                    
                    if x > 0:
                        required_connections[y][x - 1][Direction.RIGHT] = True


                    modified_a_trace = True
                else:
                    new_line += trace

            lines[y] = new_line

    
    # TODO populate the rest of the traces until the entire board is full
    # this feels like generating a valid hamiltonian path (backtracking)
    

    print_time = 0
    for y, line in enumerate(lines):
        for x, trace in enumerate(line):
            if trace not in BASE_PRINTING_TIMES:
                continue
            print_time += BASE_PRINTING_TIMES[trace] * (1 + y + 1000 * x) 

    return print_time


class Direction(Enum):
    UP = 1
    DOWN = 2
    RIGHT = 3
    LEFT = 4


if __name__ == '__main__':
    sample_inputs = [read_file(f'src/2026/resources/day9-sample-{i}') for i in range(3)]
    real_input = read_file('src/2026/resources/day9-real')

    print(f'part 1: {test([
        (TestCase(sample_inputs[0], 290521, 'sample 0')),
        (TestCase(sample_inputs[1], 50104, 'sample 1')),
        (TestCase(sample_inputs[2], 1853455, 'sample 2')),
        (TestCase(real_input, 7949369805, 'real')),
    ], part1)}')
    
    print(f'part 2: {test([
        (TestCase(sample_inputs[0], 662985, 'sample 0')),
        (TestCase(sample_inputs[2], 2663193, 'sample 2')),
        # (TestCase(real_input, 7949369805, 'real')),
    ], part2)}')
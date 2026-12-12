from functools import cache
import sys

from helper import read_file, test, TestCase


descriptions = {}

def part1(instructions: str) -> str:
    global descriptions
    descriptions = {}
    dfs.cache_clear()

    for instruction in instructions.split('\n'):
        location, description = instruction.split(' is ')
        descriptions[location] = description

    shovel_pos = dfs('SHOVEL')
    if shovel_pos:
        return ','.join(str(c) for c in shovel_pos)

    return ''


def part2(instructions: str) -> str:
    global descriptions
    descriptions = {}
    dfs.cache_clear()

    for instruction in instructions.split('\n'):
        location, description = instruction.split(' is ')
        descriptions[location] = description
    
    coordinates = {}
    for instruction in instructions.split('\n'):
        location, description = instruction.split(' is ')
        coordinates[location] = dfs(location)

    coordinates = set(c for c in coordinates.values() if c)
    min_x = sys.maxsize
    min_y = sys.maxsize
    max_x = -sys.maxsize
    max_y = -sys.maxsize
    for x, y in coordinates:
        min_x = min(min_x, x)
        min_y = min(min_y, y)
        max_x = max(max_x, x)
        max_y = max(max_y, y)

    with open('out/2026/day7-out', 'w') as output:
        for y in range(min_y, max_y + 1):
            output.write(''.join((('#' if (x,y) in coordinates else ' ') for x in range(min_x, max_x + 1))) + '\n')
    
    return ''


@cache
def dfs(location: str) -> tuple[int, int] | None:
    if location not in descriptions:
        return None

    description = descriptions[location]

    if description.startswith('at'):
        x, y = description.split('at ')[1].split(',')
        return (int(x), int(y))
    elif description.startswith('between'):
        between_location_a, between_location_b = description.split('between ')[1].split(' and ')
        between_location_a_coords = dfs(between_location_a)
        if not between_location_a_coords:
            return None
        
        between_location_b_coords = dfs(between_location_b)
        if not between_location_b_coords:
            return None
        
        x1, y1 = between_location_a_coords
        x2, y2 = between_location_b_coords
        return ((x1 + x2) // 2, (y1 + y2) // 2)
    else:
        offset, offset_location = description.split(' from ')
        offset_location_coords = dfs(offset_location)
        if not offset_location_coords:
            return None
        
        dx, dy = [int(c) for c in offset.split(',')]
        ox, oy = offset_location_coords
        return (ox + dx, oy + dy)
        

if __name__ == '__main__':
    sample_input = read_file('src/2026/resources/day7-sample')
    real_input = read_file('src/2026/resources/day7-real')

    print(test([
        (TestCase(sample_input, '10185,13797', 'sample')),
        (TestCase(real_input, '14260,19169', 'real'))
    ], part1))

    # print(part2(real_input))
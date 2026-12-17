from functools import cache
from collections import defaultdict
from z3 import Real, Solver, sat

from helper import read_file, test, TestCase


descriptions = {}
instructions_by_location = defaultdict(list)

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
    s = Solver()
    
    for instruction in instructions.split('\n'):
        location, description = instruction.split(' is ')
        
        if description.startswith('at'):
            x, y = description.split('at ')[1].split(',')
            s.add(Real(f'{location}'))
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

    x_pos = dfs_part_2('X')
    if not x_pos:
        return ''
    
    return ','.join(str(c) for c in x_pos)


def parse_locations(instruction: str) -> list[str] | None:
    location, description = instruction.split(' is ')
    
    locations = [location]
    if description.startswith('at'):
        pass
    elif description.startswith('between'):
        locations.extend(description.split('between ')[1].split(' and '))
    else:
        locations.append(description.split(' from ')[1])

    return locations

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
    # sample_input = read_file('src/2026/resources/day7-sample')
    real_input = read_file('src/2026/resources/day7-real')

    # print(test([
    #     (TestCase(sample_input, '10185,13797', 'sample')),
    #     (TestCase(real_input, '14260,19169', 'real'))
    # ], part1))

    print(part2(real_input))
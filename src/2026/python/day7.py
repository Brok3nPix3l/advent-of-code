from functools import cache
from collections import defaultdict

from helper import read_file, test, TestCase


descriptions = {}
instructions_by_location = defaultdict(list)
visited = set()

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
    global instructions_by_location
    instructions_by_location = defaultdict(list)
    global visited
    visited = set()
    dfs_part_2.cache_clear()
    parse_locations.cache_clear()

    for instruction in instructions.split('\n'):
        locations = parse_locations(instruction)
        if not locations:
            continue

        for location in locations:
            instructions_by_location[location].append(instruction)

    x_pos = dfs_part_2('X')
    if not x_pos:
        return ''
    
    return ','.join(str(c) for c in x_pos)



@cache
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


"""
the current issue is that we're not exploring all possible descriptions for a given location before giving up

e.g.
a: [b, d]
location a can be determined via either b or d
first we try b
b points to c which points back to a
a -> b -> c -> a
a is already visited, so we give up
a -> b -> c -> None
a -> b -> None
a -> None
return None
and that propagates back until we give up completely

maybe this should be bfs with a queue and visted sets per item
"""
@cache
def dfs_part_2(location: str) -> tuple[int, int] | None:
    if location not in instructions_by_location or location in visited:
        return None

    visited.add(location)
    for instruction in instructions_by_location[location]:
        location_a, description = instruction.split(' is ')
        
        if description.startswith('at'):
            x, y = description.split('at ')[1].split(',')
            return (int(x), int(y))
        elif description.startswith('between'):
            location_b, location_c = description.split('between ')[1].split(' and ')
            if location == location_a:
                location_b_coords = dfs_part_2(location_b)
                if not location_b_coords:
                    continue
            
                location_c_coords = dfs_part_2(location_c)
                if not location_c_coords:
                    continue
                
                xb, yb = location_b_coords
                xc, yc = location_c_coords
                return ((xb + xc) // 2, (yb + yc) // 2)
            elif location == location_b:
                location_a_coords = dfs_part_2(location_a)
                if not location_a_coords:
                    continue
                
                location_c_coords = dfs_part_2(location_c)
                if not location_c_coords:
                    continue

                xa, ya = location_a_coords
                xc, yc = location_c_coords
                return ((xc + xa, yc + ya))
            else:
                location_a_coords = dfs_part_2(location_a)
                if not location_a_coords:
                    continue
                
                location_b_coords = dfs_part_2(location_b)
                if not location_b_coords:
                    continue

                xa, ya = location_a_coords
                xb, yb = location_b_coords
                return ((xb + xa, yb + ya))
        else:
            offset, location_b = description.split(' from ')
            if location == location_a:
                location_b_coords = dfs_part_2(location_b)
                if not location_b_coords:
                    continue
                
                dx, dy = [int(c) for c in offset.split(',')]
                bx, by = location_b_coords
                return (bx + dx, by + dy)
            else:
                location_a_coords = dfs_part_2(location_a)
                if not location_a_coords:
                    continue
                
                dx, dy = [-int(c) for c in offset.split(',')]
                ax, ay = location_a_coords
                return (ax + dx, ay + dy)

    return None          
        

if __name__ == '__main__':
    sample_input = read_file('src/2026/resources/day7-sample')
    real_input = read_file('src/2026/resources/day7-real')

    print(test([
        (TestCase(sample_input, '10185,13797', 'sample')),
        (TestCase(real_input, '14260,19169', 'real'))
    ], part1))

    # print(part2(real_input))
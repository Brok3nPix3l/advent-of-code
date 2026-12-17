from collections import defaultdict, deque
from math import sqrt

from helper import read_file, test, TestCase


def part1(manual: str) -> int:
    seen = set()
    connected_lights = defaultdict(list)
    
    for line in manual.split('\n'):
        src, dests = line.split('-')
        for dest in dests.split(','):
            connected_lights[src].append(dest)
            connected_lights[dest].append(src)

    queue = deque((k for k, v in connected_lights.items() if len(v) == 2))
    center_light_id = -1
    while queue:
        cur = queue.popleft()
        if cur in seen:
            continue

        seen.add(cur)
        lights_to_add = [light for light in connected_lights[cur] if light not in seen]
        if len(lights_to_add) == 0:
            center_light_id = int(cur)
            break
        
        queue.extend(lights_to_add)

    return center_light_id


def part2(manual: str) -> str:
    """
    Traverse entire grid starting with any corner, and record relative coordinates
    Check if the difference between the relative coordinates of the known points (1, 2, and 3) match the differences between the relative coordinates
    Try all 8 possible grid arrangements until one of them matches
    
    Return the fixed position of the target light by starting at a known light's fixed position, subtracting its relative position, and adding the target light's relative position
    """

    seen = set()
    connected_lights = defaultdict(list)
    input_lines = manual.split('\n')

    fixed_coords: dict[int, tuple[int, int]] = {}
    for line, coords in enumerate(input_lines[:3]):
        light = line + 1
        (x, y) = coords.split(',')
        fixed_coords[light] = (int(x), int(y))

    target_light_id = int(input_lines[3])

    for line in input_lines[4:]:
        src, dests = line.split('-')
        for dest in dests.split(','):
            connected_lights[int(src)].append(int(dest))
            connected_lights[int(dest)].append(int(src))

    grid: list[list[int | None]] = [[None for _ in range(int(sqrt(len(connected_lights))))] for _ in range(int(sqrt(len(connected_lights))))]
    relative_coords: dict[int, tuple[int, int]] = {}
    queue = deque(next(iter([(k, (0,0))] for k, v in connected_lights.items() if len(v) == 2)))
    # print(queue)
    target_light_coords = ''
    moving_x, moving_y = (0, 1)
    important_light_ids = [1, 2, 3, target_light_id]
    while queue:
        cur_light, (x, y) = queue.popleft()
        if cur_light in seen:
            continue

        seen.add(cur_light)
        grid[x][y] = cur_light


        # nx = x > 0 and grid[x - 1][y] and grid[x - 1][y] not in connected_lights[cur_light]
        # ny = y > 0 and grid[x][y - 1] and grid[x][y - 1] not in connected_lights[cur_light]
        # px = x < len(grid) - 1 and grid[x + 1][y] and grid[x + 1][y] not in connected_lights[cur_light]
        # py = y < len(grid) - 1 and grid[x][y + 1] and grid[x][y + 1] not in connected_lights[cur_light]
        # if nx or ny or px or py:
            # print()

        
        # pretty_print(grid)
        if cur_light in important_light_ids:
            relative_coords[cur_light] = (x, y)
        lights_to_add = [light for light in connected_lights[cur_light] if light not in seen]
        if len(lights_to_add) == 0:
            break
        
        min_unvisited_neighbors = float('inf')
        light_with_min_neighbors = None
        for light_to_add in lights_to_add:
            cur_unvisited_neighbors = sum((1 if neighbor not in seen else 0) for neighbor in connected_lights[light_to_add])
            if cur_unvisited_neighbors < min_unvisited_neighbors:
                light_with_min_neighbors = light_to_add
                min_unvisited_neighbors = cur_unvisited_neighbors
            elif cur_unvisited_neighbors == min_unvisited_neighbors and (len(connected_lights[light_to_add]) < len(connected_lights[light_with_min_neighbors]) or x > 0 and y > 0 and x < len(grid) - 1 and y < len(grid) - 1 and light_to_add in connected_lights[grid[x + moving_x - moving_y][y + moving_y + moving_x]]):
                light_with_min_neighbors = light_to_add
                min_unvisited_neighbors = cur_unvisited_neighbors

        if light_with_min_neighbors:
            queue.append((light_with_min_neighbors, (x + moving_x, y + moving_y)))
            if min_unvisited_neighbors == 1:
                moving_x, moving_y = moving_y, -moving_x


    # try all 8 grids
    for _ in range(4):
        fx1, fy1 = fixed_coords[1]
        fx2, fy2 = fixed_coords[2]
        fx3, fy3 = fixed_coords[3]
        rx1, ry1 = relative_coords[1]
        rx2, ry2 = relative_coords[2]
        rx3, ry3 = relative_coords[3]
        rxt, ryt = relative_coords[target_light_id]
        if fx1 - fx2 == rx1 - rx2 and fy1 - fy2 == ry1 - ry2 and fx1 - fx3 == rx1 - rx3 and fy1 - fy3 == ry1 - ry3:
            target_light_coords = f'{fx1 - rx1 + rxt},{fy1 - ry1 + ryt}'
            break

        rotate(relative_coords)

    flip(relative_coords)
    for _ in range(4):
        fx1, fy1 = fixed_coords[1]
        fx2, fy2 = fixed_coords[2]
        fx3, fy3 = fixed_coords[3]
        rx1, ry1 = relative_coords[1]
        rx2, ry2 = relative_coords[2]
        rx3, ry3 = relative_coords[3]
        rxt, ryt = relative_coords[target_light_id]
        if fx1 - fx2 == rx1 - rx2 and fy1 - fy2 == ry1 - ry2 and fx1 - fx3 == rx1 - rx3 and fy1 - fy3 == ry1 - ry3:
            target_light_coords = f'{fx1 - rx1 + rxt},{fy1 - ry1 + ryt}'
            break
        
        rotate(relative_coords)

    return target_light_coords


def pretty_print(grid: list[list[int|None]]) -> None:
    # Find the max character width for each column
    col_widths = [max(len(str(row[i])) for row in grid) for i in range(len(grid[0]))]

    print()
    for row in grid:
        print("  ".join(f"{val or '':<{col_widths[i]}}" for i, val in enumerate(row)))
    print()



def rotate(positions: dict[int,tuple[int,int]]) -> None:
    for id, (x, y) in positions.items():
        positions[id] = (-y, x)


def flip(positions: dict[int,tuple[int,int]]) -> None:
    for id, (x, y) in positions.items():
        positions[id] = (x, -y)


if __name__ == '__main__':
    sample_input = read_file('src/2026/resources/day6-sample.txt')
    real_input = read_file('src/2026/resources/day6-real.txt')

    print(f'part 1: {test([
        (TestCase(sample_input, 6, 'sample')),
        (TestCase(real_input, 1582, 'real'))
    ], part1)}')
    
    
    print(f'part 2: {test([
        (TestCase("""11,20
10,22
12,20
7
""" + sample_input, '12,22', 'sample')),
        (TestCase("""47,30
29,59
56,35
2026
""" + real_input, '45,38', 'real'))
    ], part2)}')
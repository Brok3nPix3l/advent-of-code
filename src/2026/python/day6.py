from collections import defaultdict, deque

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
    while queue:
        cur = queue.popleft()
        if cur in seen:
            continue

        seen.add(cur)
        lights_to_add = [light for light in connected_lights[cur] if light not in seen]
        if len(lights_to_add) == 0:
            return int(cur)
        
        queue.extend(lights_to_add)


def part2(manual: str) -> int:
    """
    Same as part 1, but start at lights 1, 2, and 3, and stop once we reach light 2026
    
    compute the area of the grid given the length of the input
    track the current position of each light as we traverse
    """

    seen = set()
    connected_lights = defaultdict(list)
    input_lines = manual.split('\n')

    fixed_coords = {}
    for line, coords in enumerate(input_lines[:3]):
        light = line + 1
        (x, y) = coords.split(',')
        fixed_coords[light] = (x, y)

    target_light_id = input_lines[3]

    for line in input_lines[4:]:
        src, dests = line.split('-')
        for dest in dests.split(','):
            connected_lights[src].append(dest)
            connected_lights[dest].append(src)

    queue = deque([(1, fixed_coords[1]),
        (2, fixed_coords[2]),
        (3, fixed_coords[3])])
    while queue:
        cur_light, (x, y) = queue.popleft()
        if cur_light in seen:
            continue

        seen.add(cur_light)
        if cur_light == target_light_id:
            return f'{x},{y}'
        
        lights_to_add = [light for light in connected_lights[cur_light] if light not in seen]
        queue.extend(lights_to_add)


if __name__ == '__main__':
    sample_input = read_file('src/2026/resources/day6-sample.txt')
    # real_input = read_file('src/2026/resources/day6-real.txt')

    # print(test([
    #     (TestCase(sample_input, 6, 'sample')),
    #     (TestCase(real_input, 1582, 'real'))
    # ], part1))
    
    
#     print(part2("""47,30
# 29,59
# 56,35
# 2026
# """ + read_file))
    
    print(test([
        (TestCase("""11,20
10,22
12,20
7
""" + sample_input, '12,22', 'sample'))
        # (TestCase(real_input, 1582, 'real'))
    ], part2))
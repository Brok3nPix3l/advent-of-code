from re import search, compile

from helper import test, read_file, TestCase


seen = set()
APPEND_BUTTON_PATTERN = compile(r'\[(\d)\]')
MULTIPLY_BUTTON_PATTERN = compile(r'\[\*(\d)\]')
DIVIDE_BUTTON_PATTERN = compile(r'\[\/(\d)\]')
REPLACE_BUTTON_PATTERN = compile(r'\[(\d)->(\d)\]')


def part1(input: str) -> int:
    # bfs + visited set
    # record each display value and how many buttons have been pressed to reach it
    # if 3 buttons have been pressed for a given display value, stop pressing buttons
    global seen

    seen = set()
    seen.add(0)
    buttons = input.split(' ')
    queue = [(button, 0, 0) for button in buttons]
    while queue:
        button, display_value, buttons_pressed = queue.pop()
        cur_val = press(button, display_value)
        seen.add(cur_val)
        if buttons_pressed >= 2:
            continue

        queue.extend((button, cur_val, buttons_pressed + 1) for button in buttons)

    # print(list(sorted(seen)))
    
    return sum(seen)


def part2(input: str) -> int:
    # bfs + visited set
    # record each display value seen
    # if display_value has already been seen, or display_value >= 10000, stop pressing buttons
    global seen

    seen = set()
    seen.add(0)
    buttons = input.split(' ')
    queue = [(button, 0) for button in buttons]
    while queue:
        button, display_value = queue.pop()
        cur_val = press(button, display_value)
        if cur_val in seen or cur_val >= 10000:
            continue

        seen.add(cur_val)
        queue.extend((button, cur_val) for button in buttons)
        

    # print(list(sorted(seen)))
    
    return sum(seen)


def press(button: str, display_value: int) -> int:
    append_match = search(APPEND_BUTTON_PATTERN, button)
    multiply_match = search(MULTIPLY_BUTTON_PATTERN, button)
    divide_match = search(DIVIDE_BUTTON_PATTERN, button)
    replace_match = search(REPLACE_BUTTON_PATTERN, button)

    if append_match:
        display_value = int(str(display_value) + append_match.group(1))
    elif multiply_match:
        display_value *= int(multiply_match.group(1))
    elif divide_match:
        display_value //= int(divide_match.group(1))
    elif replace_match:
        display_value = int(str(display_value).replace(replace_match.group(1), replace_match.group(2)))
    elif button == '[oct]':
        display_value = int(oct(display_value)[2:])
    elif button == '[bksp]':
        if display_value < 10:
            display_value = 0
        else:
            display_value = int(str(display_value)[:-1])

    return display_value


if __name__ == '__main__':
    sample_input = read_file('src/2026/resources/day5-sample.txt')
    real_input = read_file('src/2026/resources/day5-real.txt')

    print(f'part 1: {test([
        TestCase(sample_input, 4268),
        TestCase(real_input, 29137),
        ], part1)}')
    
    print(f'part 2: {test([
        TestCase(sample_input, 35332647),
        TestCase(real_input, 39690633),
        ], part2)}')
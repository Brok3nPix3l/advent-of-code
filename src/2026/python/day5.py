from re import search, compile
from collections import defaultdict

from helper import test, read_file, TestCase


memo = defaultdict(list)
seen = set()
APPEND_BUTTON_PATTERN = compile(r'\[(\d)\]')
MULTIPLY_BUTTON_PATTERN = compile(r'\[\*(\d)\]')
DIVIDE_BUTTON_PATTERN = compile(r'\[\/(\d)\]')
REPLACE_BUTTON_PATTERN = compile(r'\[(\d)->(\d)\]')


def part1(input: str) -> int:
    # dfs + memoization
    # record each display value and how many buttons have been pressed to reach it
    # if < 3 buttons have been pressed for a given display value, try pressing all buttons again
    global memo

    memo = defaultdict(list)
    memo[0].append([])
    buttons = input.split(' ')
    dfs(buttons, 0, [])

    # for num in sorted([k for k in memo]):
    #     print(f'{num}: {memo[num]}')
    
    return sum((k for k in memo))


def part2(input: str) -> int:
    # dfs + memoization
    # record each display value and how many buttons have been pressed to reach it
    # if len(str(display_value)) >= 5, stop pressing buttons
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
        

    # print(list(sorted([k for k in seen])))
    
    return sum((k for k in seen))


def dfs(buttons: list[str], display_value: int, buttons_pressed: list[str]) -> None:
    if len(buttons_pressed) >= 3:
        return
    
    for button in buttons:
        cur_val = press(button, display_value)
        memo[cur_val].append(buttons_pressed + [button])
        dfs(buttons, cur_val, buttons_pressed + [button])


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
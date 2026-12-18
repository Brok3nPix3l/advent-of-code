from math import sqrt, ceil

from helper import read_file, test, TestCase


def part1(parameters: str) -> str:
    lines = parameters.split('\n')
    seed = lines[0].split(': ')[1]
    password_start_index = int(lines[1].split(': ')[1])
    password_length = int(lines[2].split(': ')[1])

    cur_str = seed
    cur_step = 1
    while len(cur_str) < password_start_index + password_length:
        if cur_step == 1:
            cur_str += cur_str[0]
        else:
            start = cur_step * 2 - 2
            end = cur_step - 2
            extension = cur_str[start: end: -1]
            cur_str += extension

        cur_step += 1

    # print([(seed.index(c), i % len(seed)) for i, c in enumerate(cur_str)])
    return cur_str[password_start_index - 1: password_start_index - 1 + password_length]


def part2(parameters: str) -> str:
    lines = parameters.split('\n')
    seed = lines[0].split(': ')[1]
    password_start_index = int(lines[1].split(': ')[1]) + 100000000000000
    password_length = int(lines[2].split(': ')[1])
    password_end_index = password_start_index + password_length

    return ''.join((seed[determine_index(i, len(seed)) - 1] for i in range(password_start_index, password_end_index)))


def determine_index(index: int, seed_len: int) -> int:
    while index > seed_len - 1:
        steps_required = compute_steps_required(index - seed_len)
        total_str_len = steps_required * (steps_required + 1) // 2 + seed_len
        offset_from_end = total_str_len - index
        index = steps_required + offset_from_end

    return index


def compute_steps_required(min_str_len: int) -> int:
    return int(ceil(max((1 + sqrt(1 + 4 * (min_str_len * 2))) / -2,
                        (1 - sqrt(1 + 4 * (min_str_len * 2))) / -2)))



if __name__ == '__main__':
    sample_input = read_file('src/2026/resources/day8-sample')
    real_input = read_file('src/2026/resources/day8-real')

    print(f'part 1: {test([
        (TestCase(sample_input, 'dceacbed', 'sample')),
        (TestCase(real_input, 'hfdwnrcnqcdwnqhf', 'real'))
    ], part1)}')
    
    print(f'part 2: {test([
        (TestCase(sample_input, 'edebcaac', 'sample')),
        (TestCase(real_input, 'rchfddcqnrchfnwd', 'real'))
    ], part2)}')
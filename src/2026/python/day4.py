from helper import test, read_file, TestCase


def part1(input: str) -> int:
    total_instruction_size = 0
    
    for barcode in input.split('\n'):
    
        cur_instruction_size = 1
        while not can_generate_valid_instructions(cur_instruction_size, barcode):
            cur_instruction_size += 1

        total_instruction_size += cur_instruction_size

    return total_instruction_size


def part2(input: str) -> int:
    barcode = ''.join(input.split('\n'))
    
    instruction_size = 1
    while not can_generate_valid_instructions(instruction_size, barcode):
        instruction_size += 1

    return instruction_size


def can_generate_valid_instructions(instructions_size: int, barcode: str) -> bool:
    if instructions_size >= len(barcode):
        return True

    instructions = [c for c in barcode[:instructions_size]]

    for i in range(instructions_size, len(barcode)):
        if barcode[i] == '?':
            continue

        if instructions[i % instructions_size] == '?':
            instructions[i % instructions_size] = barcode[i]
        elif instructions[i % instructions_size] != barcode[i]:
            return False

    return True

if __name__ == '__main__':
    sample_input = read_file('src/2026/resources/day4-sample.txt')
    real_input = read_file('src/2026/resources/day4-real.txt')

    print(f'part 1: {test([
        TestCase('rgbrgbrgbr', 3),
        TestCase('?rv', 2),
        TestCase('o??v???y', 5),
        TestCase('??bg?v??', 4),
        TestCase('??b?????', 1),
        TestCase('???', 1),
        TestCase(real_input, 7936, 'real')
        ], part1)}')
    
    
    print(f'part 2: {test([
        TestCase(sample_input, 16, 'sample'),
        TestCase(real_input, 1532, 'real')
        ], part2)}')
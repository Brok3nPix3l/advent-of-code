def test(inputs_and_expected: list[tuple[str, int]], program) -> str:
    attempted = 0
    failure_messages = []

    for input, expected in inputs_and_expected:
        res = program(input)
        if res != expected:
            failure_messages.append((input, f'expected {expected}', f'got {res}'))

        attempted += 1


    message = f'{attempted - len(failure_messages)} / {attempted} passed'
    
    if len(failure_messages) > 0:
        message += f'\n{failure_messages}'
    
    return message


def read_file(file_path: str) -> str:
    sample_input = None
            
    with open(file_path, 'r') as buf:
        sample_input = buf.read()

    return sample_input
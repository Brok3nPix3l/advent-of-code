from dataclasses import dataclass


@dataclass
class TestCase:
    input: str
    expected: int | str
    name: str | None = None


def test(testcases: list[TestCase], program) -> str:
    attempted = 0
    failure_messages = []

    for testcase in testcases:
        res = program(testcase.input)
        if res != testcase.expected:
            failure_messages.append((f'{testcase.name if testcase.name else testcase.input}', f'expected {testcase.expected}', f'got {res}'))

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
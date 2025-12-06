import pathlib
from typing import Tuple
def part_one(sample: bool) -> int:
    if sample:
        file = 'sample.txt'
    else:
        file = 'input.txt'
    with open(pathlib.Path(pathlib.Path(__file__).parent, file)) as file:
        line = file.readline()
        lines = line.split(',')
        return solve_part_one(lines)

def part_two(sample: bool) -> int:
    if sample:
        file = 'sample.txt'
    else:
        file = 'input.txt'
    with open(pathlib.Path(pathlib.Path(__file__).parent, file)) as file:
        line = file.readline()
        lines = line.split(',')
        return solve_part_two(lines)

def parse_line(line: str) -> tuple[int,int]:
    split = line.split('-')
    return int(split[0]), int(split[1])

def solve_part_one(lines: list[str]) -> int:
    result = 0
    for line in lines:
        start, end = parse_line(line)
        for x in range(start, end+1):
            str_rep = str(x)
            str_len = len(str_rep)
            if str_len % 2 != 0:
                continue
            if str_rep[:int(str_len/2)] == str_rep[-int(str_len/2):]:
                print(str_rep)
                result += x
    return result

def part_two_is_invalid(number: int) -> bool:
    str_rep = str(number)
    for i in range(1, int(len(str_rep)/2)+1):
        part = str_rep[:i]
        if is_repeated_substr(str_rep, part):
            return True
    return False


def is_repeated_substr(number_str: str, part: str) -> bool:
    if len(number_str) % len(part) != 0:
        return False
    repeats = int(len(number_str) / len(part))
    return part*repeats == number_str


def solve_part_two(lines: list[str]) -> int:
    result = 0
    for line in lines:
        start, end = parse_line(line)
        for x in range(start, end + 1):
            if part_two_is_invalid(x):
                print(x)
                result += x
    return result


if __name__ == "__main__":
    print(f'answer to part one is {part_one(False)}')
    # print(f'answer to part two is {part_two(False)}')
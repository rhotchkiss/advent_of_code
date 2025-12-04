import pathlib
from typing import Tuple
def part_one(sample: bool) -> int:
    if sample:
        file = 'sample.txt'
    else:
        file = 'input.txt'
    with open(pathlib.Path(pathlib.Path(__file__).parent, file)) as file:
        return solve_part_one(file.readlines())

def part_two(sample: bool) -> int:
    if sample:
        file = 'sample.txt'
    else:
        file = 'input.txt'
    with open(pathlib.Path(pathlib.Path(__file__).parent, file)) as file:
        return solve_part_two(file.readlines())

def parse_line(line: str) -> tuple[int,int]:
    split = line.split('-')
    return int(split[0]), int(split[1])

def solve_part_one(lines: list[str]) -> int:
    prior = 50
    password = 0
    for line in lines:
        change = parse_line(line)
        new = prior + change
        while new < 0:
            new += 100
        while new >= 100:
            new -= 100
        if new == 0:
            password += 1
        print(f'moved from {prior} to {new}, password is now {password}')
        prior = new
    return password

def solve_part_two(lines: list[str]) -> int:
    print('')
    prior = 50
    password = 0
    for line in lines:
        change = parse_line(line)

        wheels = 0
        #whilst we're doing more than 100; we can just get rid of 100 and plus one to the password.
        while change > 100:
            change -= 100
            wheels += 1
        while change < -100:
            change += 100
            wheels += 1
        password += wheels

        new = prior + change
        #can't be less than -99
        if new < 0:
            new += 100
            password += 1

        #can't be larger than 199
        if new > 99:
            new -= 100
            password += 1
        #
        # if new == 0:
        #     password += 1

        print(f'{line[:-1]} moved from {prior} to {new} with {wheels} wheels, password is now {password}')
        prior = new
    return password


if __name__ == "__main__":
    print(f'answer to part one is {part_one(False)}')
    print(f'answer to part two is {part_two(False)}')
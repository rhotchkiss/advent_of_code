import pytest
from pathlib import Path
from aoc.twentytwentyfive.day_two.solution import part_one, part_two

@pytest.mark.parametrize('sample, expected', [
    (True, 1227775554),
    (False, 21898734247)
])
def test_part_one(sample: bool, expected: int) -> None:
    assert part_one(sample) == expected

#8156
#8242 => too high

@pytest.mark.parametrize('sample, expected', [
    (True, 4174379265),
    (False, 28915664389)
])
def test_part_two(sample: bool, expected: int) -> None:
    assert part_two(sample) == expected
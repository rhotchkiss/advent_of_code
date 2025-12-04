import pytest
from pathlib import Path
from aoc.twentytwentyfive.day_two.solution import part_one, part_two

@pytest.mark.parametrize('sample, expected', [
    (True, 3),
    (False, 1154)
])
def test_part_one(sample: bool, expected: int) -> None:
    assert part_one(sample) == expected

#8156
#8242 => too high

@pytest.mark.parametrize('sample, expected', [
    (True, 6),
    (False, 6819)
])
def test_part_two(sample: bool, expected: int) -> None:
    assert part_two(sample) == expected
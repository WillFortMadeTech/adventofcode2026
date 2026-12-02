import pytest
from elves import get_occurrences, multiply_three_most_common

# with open("input.txt") as file:
#    content = file.read()


@pytest.mark.parametrize(
    "input_str,expected",
    [
        ["25\n60", [[25, 1], [60, 1]]],
        ["26\n72", [[26, 1], [72, 1]]],
        ["26\n72\n26", [[26, 2], [72, 1]]],
    ],
)
def test_returns_occurrences(input_str, expected):
    assert get_occurrences(input_str) == expected


@pytest.mark.parametrize(
    "input_str,expected",
    [
        ["25\n60", 1500],
        ["26\n72\n95", 177840],
        ["26\n72\n26\n72\n2\n56\n45", 3744],
    ],
)
def test_multiply_three_most_common(input_str, expected):
    assert multiply_three_most_common(input_str) == expected

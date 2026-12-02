import pytest
from elves import get_occurrences

# with open("input.txt") as file:
#    content = file.read()


@pytest.mark.parametrize(
    "input_str,expected",
    [
        ["25^M60", [[25, 1], [60, 1]]],
        ["26^M72", [[26, 1], [72, 1]]],
        ["26^M72^M26", [[26, 2], [72, 1]]],
    ],
)
def test_returns_occurrences(input_str, expected):
    assert get_occurrences(input_str) == expected

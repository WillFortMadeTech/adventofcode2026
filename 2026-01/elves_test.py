import pytest
from elves import get_occurrences

# with open("input.txt") as file:
#    content = file.read()


@pytest.mark.parametrize("input_str,expected", [
    ["25^M60", ["25", "60"]],
    ["26^M60", ["26", "60"]],
    ["36^M60", ["36", "60"]],
    ["86^M62", ["86", "62"]],
])
def test_can_split_a_line_into_two_values(input_str, expected):
    assert get_occurrences(input_str) == expected


@pytest.mark.parametrize("input_arr,expected", [
    [["25", "60"], [25, 60]],
])
def test_can_return_values_as_integers(input_arr, expected):
    assert get_occurrences(input_arr) == expected

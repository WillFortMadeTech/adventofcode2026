import pytest
from elves import get_occurrences

# with open("input.txt") as file:
#    content = file.read()

import_string_as_array_tests = [
    ("25^M60", ["25", "60"]),
    ("26^M60", ["26", "60"]),
    ("36^M60", ["36", "60"]),
    ("86^M62", ["86", "62"]),
]

get_count_tests = [
    (["25", "60"], [25, 60]),
]


@pytest.mark.parametrize("input_str,expected", import_string_as_array_tests)
def test_import_string_as_array(input_str, expected):
    assert get_occurrences(input_str) == expected


@pytest.mark.parametrize("input_arr,expected", get_count_tests)
def test_return_integers(input_arr, expected):
    assert get_occurrences(input_arr) == expected

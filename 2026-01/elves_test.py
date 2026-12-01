import pytest
from elves import codeFinder

# with open("input.txt") as file:
#    content = file.read()

import_string_as_array_tests = [
    ("25^M60", ["25", "60"]),
    ("26^M60", ["26", "60"]),
    ("36^M60", ["36", "60"]),
    ("86^M62", ["86", "62"]),
]


@pytest.mark.parametrize("input_str,expected", import_string_as_array_tests)
def test_import_string_as_array(input_str, expected):
    assert codeFinder(input_str) == expected

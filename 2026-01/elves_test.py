import pytest
from elves import codeFinder

# with open("input.txt") as file:
#    content = file.read()

tests = [
    ("25^M60", ["25", "60"]),
    ("26^M60", ["26", "60"]),
]


@pytest.mark.parametrize("input_str,expected", tests)
def test_import_string_as_array(input_str, expected):
    assert codeFinder(input_str) == expected

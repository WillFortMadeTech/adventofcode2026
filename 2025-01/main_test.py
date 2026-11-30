import pytest
from main import codeFinder


@pytest.mark.parametrize("input_str,expected", [["L2\nR30", ["L2", "R30"]]])
def test_import_string_as_array(input_str, expected):
    assert codeFinder(input_str) == expected

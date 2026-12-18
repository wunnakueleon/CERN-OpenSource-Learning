from example_file import add
import pytest

def test_deprecation_warning():
    with pytest.warns(DeprecationWarning):
        add(3,4)


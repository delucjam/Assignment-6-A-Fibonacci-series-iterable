from fibonacci import Fibonacci
import pytest

def test_1():
    with pytest.raises(ValueError):
        step1 = [x for x in Fibonacci('')]


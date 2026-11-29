from fibonacci import Fibonacci
import pytest

def test_1():
    with pytest.raises(ValueError):
        step1 = [x for x in Fibonacci('')]

def test_2():
    step2 = [x for x in Fibonacci(0)]
    assert step2 == [0]

def test_3():
    step3 = [x for x in Fibonacci(1)]
    assert step3 == [0,1]

def test_4():
    step4 = [x for x in Fibonacci(2)]
    assert step4 == [0,1,1]

def test_5():
    step5 = [x for x in Fibonacci(4)]
    assert step5 == [0,1,1,2,3]
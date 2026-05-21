import pytest

from student_utils import (
    calculate_average,
    get_grade,
    is_pass
)


def test_calculate_average():
    assert calculate_average([80, 90, 100]) == 90


def test_calculate_average_empty():
    with pytest.raises(ValueError):
        calculate_average([])


def test_get_grade_A():
    assert get_grade(95) == "A"


def test_get_grade_fail():
    assert get_grade(20) == "F"


def test_is_pass_true():
    assert is_pass(50) is True


def test_is_pass_false():
    assert is_pass(30) is False

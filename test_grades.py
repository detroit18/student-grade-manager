import pytest
from grades import calculate_average, get_highest_grade, is_valid_grade, get_status

def test_calculate_average():
    assert calculate_average([100, 85, 90]) == pytest.approx(91.67, abs=0.01)
    assert calculate_average([70, 70, 70]) == 70
    assert calculate_average([]) == 0
    assert calculate_average([50, 50, 50]) == 50

def test_get_highest_grade():
    assert get_highest_grade([100, 85, 90]) == 100
    assert get_highest_grade([70, 70, 70]) == 70
    assert get_highest_grade([]) == 0
    assert get_highest_grade([50, 50, 50]) == 50

def test_is_valid_grade():
    assert is_valid_grade(100) == True
    assert is_valid_grade(0) == True
    assert is_valid_grade(-1) == False
    assert is_valid_grade(101) == False
    assert is_valid_grade(5.5) == False
    assert is_valid_grade(True) == False

def test_get_status():
    assert get_status(90) == "Passed"
    assert get_status(60) == "Passed"
    assert get_status(59) == "Failed"
    assert get_status(100) == "Passed"
    assert get_status(0) == "Failed"

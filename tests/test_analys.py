import pytest

from src.analys import average_grade


def test_average_grade_simple():
    grades = [
        {"student_id": 1, "subject_id": 10, "value": 4, "date": "2024-09-01"},
        {"student_id": 2, "subject_id": 10, "value": 5, "date": "2024-09-02"},
        {"student_id": 1, "subject_id": 10, "value": 3, "date": "2024-09-03"},
    ]
    assert average_grade(grades, 10) == pytest.approx(4.0)


def test_average_grade_rounds_to_two_digits():
    grades = [
        {"student_id": 1, "subject_id": 10, "value": 4, "date": "2024-09-01"},
        {"student_id": 1, "subject_id": 10, "value": 5, "date": "2024-09-02"},
        {"student_id": 1, "subject_id": 10, "value": 5, "date": "2024-09-03"},
    ]
    assert average_grade(grades, 10) == 4.67


def test_average_grade_returns_none_if_no_grades_for_subject():
    grades = [
        {"student_id": 1, "subject_id": 10, "value": 5, "date": "2024-09-01"},
    ]
    assert average_grade(grades, 99) is None


def test_average_grade_returns_none_for_empty_list():
    assert average_grade([], 10) is None


def test_average_grade_ignores_other_subjects():
    grades = [
        {"student_id": 1, "subject_id": 10, "value": 2, "date": "2024-09-01"},
        {"student_id": 1, "subject_id": 20, "value": 5, "date": "2024-09-02"},
        {"student_id": 2, "subject_id": 20, "value": 5, "date": "2024-09-03"},
    ]
    assert average_grade(grades, 20) == pytest.approx(5.0)


def test_average_grade_single_value():
    grades = [
        {"student_id": 1, "subject_id": 10, "value": 5, "date": "2024-09-01"},
    ]
    assert average_grade(grades, 10) == 5.0

"""Тесты загрузки и очистки CSV."""

from src.load import clean_grades, load_grades


def test_clean_grades_filters_invalid_rows():
    raw = [
        {"student_id": "1", "student": "Иван", "subject": "Математика",
         "grade": "5", "date": "2026-09-01"},
        {"student_id": "2", "student": "Петр", "subject": "Физика",
         "grade": "", "date": "2026-09-02"},
        {"student_id": "3", "student": "Анна", "subject": "Физика",
         "grade": "9", "date": "2026-09-03"},
        {"student_id": "4", "student": "Олег", "subject": "Химия",
         "grade": "4", "date": "2026-09-04"},
        {"student_id": "5", "student": "Мария", "subject": "Информатика",
         "grade": "4", "date": "not-a-date"},
    ]

    cleaned, skipped = clean_grades(raw)

    assert len(cleaned) == 1
    assert skipped == 4
    assert cleaned[0]["subject"] == "Математика"
    assert cleaned[0]["value"] == 5
    assert cleaned[0]["subject_id"] == 1


def test_load_grades_from_project_csv():
    grades, skipped = load_grades("data/grades.csv")

    assert len(grades) == 12
    assert skipped == 2

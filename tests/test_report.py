"""Тесты формирования отчёта и графиков."""

import os

from src.report import build_charts, build_report


def _sample_grades():
    return [
        {"student_id": 1, "student": "Иван", "subject_id": 1,
         "subject": "Математика", "value": 5, "date": "2026-09-01"},
        {"student_id": 2, "student": "Анна", "subject_id": 2,
         "subject": "Физика", "value": 3, "date": "2026-09-02"},
    ]


def test_build_report_contains_stats():
    report = build_report(_sample_grades(), skipped=2)

    assert "ОТЧЁТ ПО УСПЕВАЕМОСТИ" in report
    assert "Загружено записей: 2" in report
    assert "Отброшено при очистке: 2" in report
    assert "Средний балл: 4.0" in report
    assert "Математика" in report


def test_build_charts_creates_three_png_files(tmp_path):
    out_dir = os.path.join(str(tmp_path), "reports")
    charts = build_charts(_sample_grades(), output_dir=out_dir)

    assert len(charts) == 3
    for path in charts:
        assert os.path.exists(path)
        assert os.path.getsize(path) > 0

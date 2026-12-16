from __future__ import annotations

import csv
from datetime import date

VALID_GRADES = {2, 3, 4, 5}

SUBJECT_IDS = {
    "Математика": 1,
    "Физика": 2,
    "Информатика": 3,
}


def clean_grades(raw_rows: list[dict]) -> tuple[list[dict], int]:
    cleaned: list[dict] = []
    skipped = 0

    for row in raw_rows:
        subject = (row.get("subject") or "").strip()
        grade_raw = (row.get("grade") or "").strip()
        date_raw = (row.get("date") or "").strip()

        if subject not in SUBJECT_IDS or not grade_raw or not date_raw:
            skipped += 1
            continue

        try:
            grade = int(grade_raw)
            parsed_date = date.fromisoformat(date_raw)
        except ValueError:
            skipped += 1
            continue

        if grade not in VALID_GRADES:
            skipped += 1
            continue

        cleaned.append(
            {
                "student_id": int(row["student_id"]),
                "student": (row.get("student") or "").strip(),
                "subject_id": SUBJECT_IDS[subject],
                "subject": subject,
                "value": grade,
                "date": parsed_date.isoformat(),
            }
        )

    return cleaned, skipped


def load_grades(csv_path: str) -> tuple[list[dict], int]:
    """Читает CSV-файл и возвращает очищенные записи и число пропусков."""
    with open(csv_path, encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        raw_rows = list(reader)
    return clean_grades(raw_rows)

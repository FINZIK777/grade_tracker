"""Анализ успеваемости: средний балл по предмету."""

from __future__ import annotations


def average_grade(grades: list[dict], subject_id: int) -> float | None:
    """Возвращает средний балл по предмету.

    Если по предмету нет оценок — возвращает None.
    Результат округляется до двух знаков после запятой.

    Каждая запись в grades — словарь с ключами:
    student_id, subject_id, value, date.
    """
    values = [g["value"] for g in grades if g["subject_id"] == subject_id]
    if not values:
        return None
    return round(sum(values) / len(values), 2)

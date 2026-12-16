"""Анализ успеваемости: средний балл по предмету и общие метрики."""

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


def basic_stats(grades: list[dict]) -> dict:
    """Среднее, минимум, максимум и количество оценок по всем данным."""
    if not grades:
        return {"mean": None, "min": None, "max": None, "count": 0}
    values = [g["value"] for g in grades]
    return {
        "mean": round(sum(values) / len(values), 2),
        "min": min(values),
        "max": max(values),
        "count": len(values),
    }


def average_by_subject(grades: list[dict]) -> dict[str, float]:
    """Средний балл по каждому предмету (по названию)."""
    by_subject: dict[str, list[int]] = {}
    for g in grades:
        by_subject.setdefault(g["subject"], []).append(g["value"])
    return {
        subject: round(sum(vals) / len(vals), 2)
        for subject, vals in by_subject.items()
        if vals
    }


def grade_distribution(grades: list[dict]) -> dict[int, int]:
    """Сколько раз встречается каждая оценка (2, 3, 4, 5)."""
    dist = {2: 0, 3: 0, 4: 0, 5: 0}
    for g in grades:
        if g["value"] in dist:
            dist[g["value"]] += 1
    return dist


def average_trend_by_date(grades: list[dict]) -> list[tuple[str, float]]:
    """Средний балл по датам (для графика тренда)."""
    by_date: dict[str, list[int]] = {}
    for g in grades:
        by_date.setdefault(g["date"], []).append(g["value"])
    return [
        (d, round(sum(vals) / len(vals), 2))
        for d, vals in sorted(by_date.items())
    ]

"""Формирование текстового отчёта и графиков по успеваемости."""

from __future__ import annotations

import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from src.analys import (  # noqa: E402
    average_by_subject,
    average_trend_by_date,
    basic_stats,
    grade_distribution,
)


def build_report(grades: list[dict], skipped: int) -> str:
    """Собирает текстовый отчёт с выводами."""
    stats = basic_stats(grades)
    by_subject = average_by_subject(grades)
    dist = grade_distribution(grades)

    lines = [
        "=== ОТЧЁТ ПО УСПЕВАЕМОСТИ ===",
        f"Загружено записей: {stats['count']}",
        f"Отброшено при очистке: {skipped}",
        f"Средний балл: {stats['mean']}",
        f"Минимум: {stats['min']}, Максимум: {stats['max']}",
        "",
        "Средний балл по предметам:",
    ]
    for subject, avg in sorted(by_subject.items()):
        lines.append(f"  - {subject}: {avg}")

    lines.append("")
    lines.append("Распределение оценок:")
    for grade, count in sorted(dist.items()):
        lines.append(f"  - {grade}: {count}")

    if by_subject:
        best_subject = max(by_subject.items(), key=lambda x: x[1])[0]
    else:
        best_subject = "—"

    lines.extend(
        [
            "",
            f"Вывод: лучший средний результат у предмета «{best_subject}».",
        ]
    )
    return "\n".join(lines)


def build_charts(grades: list[dict], output_dir: str = "reports") -> list[str]:
    """Строит 3 графика и сохраняет PNG-файлы. Возвращает пути к файлам."""
    os.makedirs(output_dir, exist_ok=True)
    paths: list[str] = []

    # 1. Средний балл по предметам
    by_subject = average_by_subject(grades)
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(
        list(by_subject.keys()),
        list(by_subject.values()),
        color="#4C78A8",
    )
    ax.set_title("Средний балл по предметам")
    ax.set_ylabel("Средний балл")
    ax.set_ylim(0, 5.5)
    p1 = os.path.join(output_dir, "chart_subjects.png")
    fig.tight_layout()
    fig.savefig(p1)
    plt.close(fig)
    paths.append(p1)

    # 2. Распределение оценок
    dist = grade_distribution(grades)
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(
        [str(k) for k in dist.keys()],
        list(dist.values()),
        color="#F58518",
    )
    ax.set_title("Распределение оценок")
    ax.set_xlabel("Оценка")
    ax.set_ylabel("Количество")
    p2 = os.path.join(output_dir, "chart_distribution.png")
    fig.tight_layout()
    fig.savefig(p2)
    plt.close(fig)
    paths.append(p2)

    # 3. Тренд среднего балла по датам (stretch)
    trend = average_trend_by_date(grades)
    dates = [t[0] for t in trend]
    values = [t[1] for t in trend]
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(dates, values, marker="o", color="#54A24B")
    ax.set_title("Динамика среднего балла по датам")
    ax.set_ylabel("Средний балл")
    ax.tick_params(axis="x", rotation=45)
    p3 = os.path.join(output_dir, "chart_trend.png")
    fig.tight_layout()
    fig.savefig(p3)
    plt.close(fig)
    paths.append(p3)

    return paths

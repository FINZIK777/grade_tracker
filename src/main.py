"""CLI-запуск мини-анализатора успеваемости."""

from __future__ import annotations

import argparse
import os

from src.load import load_grades
from src.report import build_charts, build_report


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Мини-анализатор успеваемости"
    )
    parser.add_argument(
        "--csv",
        default="data/grades.csv",
        help="Путь к CSV",
    )
    parser.add_argument(
        "--out",
        default="reports",
        help="Папка для отчёта и графиков",
    )
    args = parser.parse_args()

    grades, skipped = load_grades(args.csv)
    report = build_report(grades, skipped)

    os.makedirs(args.out, exist_ok=True)
    report_path = os.path.join(args.out, "report.txt")
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report)

    charts = build_charts(grades, args.out)

    print(report)
    print("\nСохранённые файлы:")
    for path in [report_path, *charts]:
        print(f" - {path}")


if __name__ == "__main__":
    main()

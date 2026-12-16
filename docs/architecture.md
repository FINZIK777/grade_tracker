# Архитектура мини-анализатора успеваемости

## Схема модулей

```mermaid
flowchart LR
    CSV[data/grades.csv] --> LOAD[src/load.py\nload_grades / clean_grades]
    LOAD -->|list[dict] + skipped| ANALYS[src/analys.py\nbasic_stats, average_by_subject,\ngrade_distribution, average_trend_by_date]
    LOAD --> REPORT[src/report.py\nbuild_report / build_charts]
    ANALYS --> REPORT
    REPORT --> OUT1[reports/report.txt]
    REPORT --> OUT2[reports/chart_subjects.png]
    REPORT --> OUT3[reports/chart_distribution.png]
    REPORT --> OUT4[reports/chart_trend.png]
    MAIN[src/main.py CLI] --> LOAD
    MAIN --> REPORT